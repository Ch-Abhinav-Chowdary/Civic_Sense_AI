"""
Complaint service - business logic for complaints
"""
from sqlalchemy.orm import Session
from sqlalchemy import desc, func, or_
from typing import Optional, List
from datetime import datetime, timedelta

from app.models.complaint import Complaint, IncidentCluster
from app.schemas.complaint import (
    ComplaintCreate, ComplaintResponse, IncidentClusterResponse,
    ComplaintUpdate, ComplaintListResponse
)
from app.services.ml_service import MLService


class ComplaintService:
    """Service for complaint operations"""
    
    def __init__(self, db: Session):
        self.db = db
        self.ml_service = MLService(db)
    
    async def create_complaint(self, complaint_data: ComplaintCreate) -> ComplaintResponse:
        """Create a new complaint and process with AI"""
        # Create complaint
        complaint_data_dict = complaint_data.model_dump(exclude={"media_attachments", "raw_data"})
        
        # Extract duration from raw_data if available
        duration_hours = 0.0
        if complaint_data.raw_data and "duration_unresolved_hours" in complaint_data.raw_data:
            duration_hours = float(complaint_data.raw_data["duration_unresolved_hours"])
        
        complaint = Complaint(
            **complaint_data_dict,
            media_attachments=complaint_data.media_attachments,
            raw_data=complaint_data.raw_data,
            duration_unresolved_hours=duration_hours
        )
        
        # Process with AI
        await self._process_complaint_with_ai(complaint)
        
        self.db.add(complaint)
        self.db.commit()
        self.db.refresh(complaint)
        
        # Try to cluster with existing complaints
        await self._attempt_clustering(complaint)
        
        return ComplaintResponse.model_validate(complaint)
    
    async def _process_complaint_with_ai(self, complaint: Complaint):
        """Process complaint with AI models"""
        # Classify
        classification = await self.ml_service.classify_complaint({
            "complaint_text": complaint.complaint_text,
            "language": complaint.language
        })
        complaint.service_category = classification["service_category"]
        complaint.classification_confidence = classification["confidence"]
        
        # Score severity
        duration_hours = complaint.duration_unresolved_hours if complaint.duration_unresolved_hours is not None else 0.0
        severity = await self.ml_service.score_severity({
            "complaint_text": complaint.complaint_text,
            "service_category": complaint.service_category,
            "location_ward": complaint.location_ward,
            "location_city": complaint.location_city,
            "duration_unresolved_hours": duration_hours,
            "complaint_count": 1,
            "vulnerable_population": complaint.vulnerable_population,
            "proximity_to_hospital": complaint.proximity_to_hospital,
            "proximity_to_school": complaint.proximity_to_school
        })
        
        complaint.severity_score = severity["severity_score"]
        complaint.human_harm_score = severity["human_harm_score"]
        complaint.risk_level = severity["risk_level"]
    
    async def _attempt_clustering(self, complaint: Complaint):
        """Attempt to cluster complaint with existing ones"""
        # Only try to cluster if there are existing clusters
        # Don't create clusters here - that's done by ClusterService
        existing_clusters = self.db.query(IncidentCluster).filter(
            IncidentCluster.service_category == complaint.service_category
        ).first()
        
        if not existing_clusters:
            # No existing clusters, skip clustering (will be done by ClusterService)
            return
        
        # Find similar complaints that are already in clusters
        similar = self.db.query(Complaint).filter(
            Complaint.id != complaint.id,
            Complaint.service_category == complaint.service_category,
            Complaint.incident_cluster_id.isnot(None),
            Complaint.status.in_(["pending", "in_progress"])
        ).limit(10).all()
        
        if similar:
            # Use ML service to find best cluster match
            cluster_id = await self.ml_service.find_best_cluster(complaint, similar)
            if cluster_id:
                complaint.incident_cluster_id = cluster_id
                self.db.commit()
    
    async def get_complaint(self, complaint_id: int) -> Optional[ComplaintResponse]:
        """Get a complaint by ID"""
        complaint = self.db.query(Complaint).filter(Complaint.id == complaint_id).first()
        return ComplaintResponse.model_validate(complaint) if complaint else None
    
    async def update_complaint(
        self,
        complaint_id: int,
        update_data: ComplaintUpdate
    ) -> Optional[ComplaintResponse]:
        """Update a complaint"""
        complaint = self.db.query(Complaint).filter(Complaint.id == complaint_id).first()
        if not complaint:
            return None
        
        for key, value in update_data.model_dump(exclude_unset=True).items():
            setattr(complaint, key, value)
        
        self.db.commit()
        self.db.refresh(complaint)
        return ComplaintResponse.model_validate(complaint)
    
    async def list_complaints(
        self,
        skip: int = 0,
        limit: int = 100,
        category: Optional[str] = None,
        ward: Optional[str] = None,
        status: Optional[str] = None,
        min_severity: Optional[float] = None
    ) -> ComplaintListResponse:
        """List complaints with filters"""
        query = self.db.query(Complaint)
        
        if category:
            query = query.filter(Complaint.service_category == category)
        if ward:
            query = query.filter(Complaint.location_ward == ward)
        if status:
            query = query.filter(Complaint.status == status)
        if min_severity:
            query = query.filter(Complaint.severity_score >= min_severity)
        
        total = query.count()
        complaints = query.order_by(desc(Complaint.severity_score)).offset(skip).limit(limit).all()
        
        return ComplaintListResponse(
            total=total,
            skip=skip,
            limit=limit,
            complaints=[ComplaintResponse.model_validate(c) for c in complaints]
        )
    
    async def list_incident_clusters(
        self,
        skip: int = 0,
        limit: int = 50,
        min_severity: Optional[float] = None,
        status: Optional[str] = None
    ) -> List[IncidentClusterResponse]:
        """List incident clusters prioritized by severity"""
        query = self.db.query(IncidentCluster)
        
        if min_severity:
            query = query.filter(IncidentCluster.max_severity_score >= min_severity)
        if status:
            query = query.filter(IncidentCluster.status == status)
        
        clusters = query.order_by(
            desc(IncidentCluster.max_severity_score),
            desc(IncidentCluster.complaint_count)
        ).offset(skip).limit(limit).all()
        
        return [IncidentClusterResponse.model_validate(c) for c in clusters]
    
    async def get_incident_cluster(self, cluster_id: int) -> Optional[IncidentClusterResponse]:
        """Get incident cluster with all complaints"""
        cluster = self.db.query(IncidentCluster).filter(IncidentCluster.id == cluster_id).first()
        if not cluster:
            return None
        
        return IncidentClusterResponse.model_validate(cluster)


"""
ML Service - AI/ML model operations
"""
from sqlalchemy.orm import Session
from typing import Dict, Any, List, Optional
import numpy as np

from app.models.complaint import Complaint, IncidentCluster
from app.ml.classifier import ComplaintClassifier
from app.ml.severity_scorer import SeverityScorer
from app.ml.clustering import ComplaintClustering
from app.ml.explainer import AIExplainer
from app.core.config import settings


class MLService:
    """Service for ML/AI operations"""
    
    def __init__(self, db: Session):
        self.db = db
        self.classifier = ComplaintClassifier()
        self.severity_scorer = SeverityScorer()
        self.clustering = ComplaintClustering()
        self.explainer = AIExplainer()
    
    async def classify_complaint(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Classify complaint into service category"""
        result = await self.classifier.classify(
            text=request["complaint_text"],
            language=request.get("language", "en")
        )
        return result
    
    async def score_severity(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate severity and human harm score"""
        result = await self.severity_scorer.score(
            complaint_text=request["complaint_text"],
            service_category=request["service_category"],
            location_ward=request.get("location_ward"),
            location_city=request.get("location_city"),
            duration_unresolved_hours=request.get("duration_unresolved_hours", 0.0),
            complaint_count=request.get("complaint_count", 1),
            vulnerable_population=request.get("vulnerable_population", False),
            proximity_to_hospital=request.get("proximity_to_hospital"),
            proximity_to_school=request.get("proximity_to_school"),
            health_risk_keywords=request.get("health_risk_keywords", [])
        )
        return result
    
    async def explain_priority(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Generate AI explanation for why incident is urgent"""
        cluster_id = request.get("cluster_id")
        cluster = self.db.query(IncidentCluster).filter(IncidentCluster.id == cluster_id).first()
        
        if not cluster:
            return {"error": "Cluster not found"}
        
        explanation = await self.explainer.explain(cluster)
        return explanation
    
    async def cluster_complaints(self, complaint_ids: List[int]) -> Dict[str, Any]:
        """Cluster related complaints"""
        complaints = self.db.query(Complaint).filter(Complaint.id.in_(complaint_ids)).all()
        if len(complaints) < 2:
            return {"error": "Need at least 2 complaints to cluster"}
        
        clusters = await self.clustering.cluster(complaints)
        return clusters
    
    async def find_best_cluster(
        self,
        complaint: Complaint,
        candidates: List[Complaint]
    ) -> Optional[int]:
        """Find best existing cluster for a complaint"""
        if not candidates:
            return None
        
        # Get embeddings and find most similar
        best_match = await self.clustering.find_most_similar(complaint, candidates)
        if best_match and best_match.incident_cluster_id:
            return best_match.incident_cluster_id
        
        return None


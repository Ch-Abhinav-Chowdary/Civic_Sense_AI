"""
Cluster Service - Creates and manages incident clusters
"""
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from typing import List, Optional
from datetime import datetime
from app.models.complaint import Complaint, IncidentCluster


class ClusterService:
    """Service for creating and managing incident clusters"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def create_clusters_from_complaints(self, min_severity: float = 0.3) -> int:
        """
        Create clusters from existing complaints that don't have clusters.
        Groups complaints by category, location, and similarity.
        """
        # Get unclustered complaints with minimum severity
        # Also include complaints with severity >= 0.5 even if status is not pending/in_progress
        unclustered = self.db.query(Complaint).filter(
            Complaint.incident_cluster_id.is_(None),
            Complaint.severity_score >= min_severity
        ).all()
        
        if not unclustered:
            # Check if there are any unclustered complaints at all
            total_unclustered = self.db.query(Complaint).filter(
                Complaint.incident_cluster_id.is_(None)
            ).count()
            print(f"  No unclustered complaints found with severity >= {min_severity}")
            print(f"  Total unclustered complaints: {total_unclustered}")
            if total_unclustered > 0:
                # Show severity distribution
                severities = self.db.query(Complaint.severity_score).filter(
                    Complaint.incident_cluster_id.is_(None)
                ).all()
                if severities:
                    min_sev = min(s[0] or 0.0 for s in severities)
                    max_sev = max(s[0] or 0.0 for s in severities)
                    avg_sev = sum(s[0] or 0.0 for s in severities) / len(severities)
                    print(f"  Severity range: {min_sev:.2f} - {max_sev:.2f} (avg: {avg_sev:.2f})")
            return 0
        
        print(f"  Found {len(unclustered)} unclustered complaints with severity >= {min_severity}")
        
        clusters_created = 0
        
        # Group by category and location
        grouped = {}
        for complaint in unclustered:
            # Use category, ward, and city as grouping key
            key = (
                complaint.service_category or "other",
                complaint.location_ward or "unknown",
                complaint.location_city or "unknown"
            )
            
            if key not in grouped:
                grouped[key] = []
            grouped[key].append(complaint)
        
        print(f"  Grouped into {len(grouped)} potential clusters")
        
        # Create clusters for groups with 2+ complaints or high severity
        for key, complaints in grouped.items():
            category, ward, city = key
            
            # Only create cluster if:
            # - 2+ complaints in same category/location, OR
            # - 1 complaint with high severity (>= 0.6, lowered from 0.7)
            max_severity = max(c.severity_score or 0.0 for c in complaints)
            
            if len(complaints) >= 2:
                print(f"    Creating cluster: {category} in {ward} ({len(complaints)} complaints, max severity: {max_severity:.2f})")
                cluster = await self._create_cluster(complaints, category, ward, city)
                if cluster:
                    clusters_created += 1
            elif len(complaints) == 1 and max_severity >= 0.6:
                print(f"    Creating cluster: {category} in {ward} (1 high-severity complaint: {max_severity:.2f})")
                cluster = await self._create_cluster(complaints, category, ward, city)
                if cluster:
                    clusters_created += 1
        
        return clusters_created
    
    async def _create_cluster(
        self,
        complaints: List[Complaint],
        category: str,
        ward: Optional[str],
        city: Optional[str]
    ) -> Optional[IncidentCluster]:
        """Create a cluster from a list of complaints"""
        if not complaints:
            return None
        
        # Skip if any complaint already has a cluster
        if any(c.incident_cluster_id is not None for c in complaints):
            print(f"      Skipping: Some complaints already clustered")
            return None
        
        # Calculate cluster metrics
        severity_scores = [c.severity_score or 0.0 for c in complaints]
        human_harm_scores = [c.human_harm_score or 0.0 for c in complaints]
        
        # Calculate centroid (average location)
        lats = [c.location_lat for c in complaints if c.location_lat]
        lons = [c.location_lon for c in complaints if c.location_lon]
        
        centroid_lat = sum(lats) / len(lats) if lats else None
        centroid_lon = sum(lons) / len(lons) if lons else None
        
        # Find earliest and latest reports
        reported_dates = [c.reported_at for c in complaints if c.reported_at]
        first_reported = min(reported_dates) if reported_dates else datetime.now()
        last_reported = max(reported_dates) if reported_dates else datetime.now()
        
        # Calculate duration
        duration_hours = (last_reported - first_reported).total_seconds() / 3600
        
        # Check for vulnerable population
        vulnerable = any(c.vulnerable_population for c in complaints)
        
        # Check proximity to infrastructure
        has_hospital_proximity = any(
            c.proximity_to_hospital is not None and c.proximity_to_hospital < 2.0
            for c in complaints
        )
        
        # Generate cluster name
        cluster_name = f"{category.replace('_', ' ').title()} Issue"
        if ward:
            cluster_name += f" - {ward}"
        elif city:
            cluster_name += f" - {city}"
        
        # Create cluster
        cluster = IncidentCluster(
            cluster_name=cluster_name,
            service_category=category,
            primary_location_ward=ward,
            primary_location_city=city,
            location_centroid_lat=centroid_lat,
            location_centroid_lon=centroid_lon,
            complaint_count=len(complaints),
            max_severity_score=max(severity_scores) if severity_scores else 0.0,
            avg_severity_score=sum(severity_scores) / len(severity_scores) if severity_scores else 0.0,
            max_human_harm_score=max(human_harm_scores) if human_harm_scores else 0.0,
            first_reported_at=first_reported,
            last_reported_at=last_reported,
            duration_unresolved_hours=duration_hours,
            vulnerable_population_affected=vulnerable,
            proximity_to_critical_infrastructure=has_hospital_proximity,
            status="active",
            ai_explanation=self._generate_explanation(complaints, category, ward)
        )
        
        try:
            self.db.add(cluster)
            self.db.flush()  # Get cluster ID
            
            # Assign complaints to cluster
            for complaint in complaints:
                # Double-check complaint isn't already clustered
                if complaint.incident_cluster_id is None:
                    complaint.incident_cluster_id = cluster.id
                else:
                    print(f"      Warning: Complaint {complaint.id} already has cluster {complaint.incident_cluster_id}")
            
            self.db.commit()
            self.db.refresh(cluster)
            
            print(f"      ✓ Cluster created: ID {cluster.id}, {len(complaints)} complaints, max severity: {max(severity_scores):.2f}")
            return cluster
        except Exception as e:
            print(f"      ✗ Error creating cluster: {e}")
            import traceback
            traceback.print_exc()
            self.db.rollback()
            return None
    
    def _generate_explanation(
        self,
        complaints: List[Complaint],
        category: str,
        ward: Optional[str]
    ) -> str:
        """Generate AI explanation for cluster"""
        count = len(complaints)
        explanations = []
        
        if count > 1:
            explanations.append(f"{count} related complaints")
        
        if ward:
            explanations.append(f"concentrated in {ward}")
        
        category_names = {
            "water_supply": "water supply disruption",
            "sanitation": "sanitation issue",
            "healthcare": "healthcare access problem",
            "roads_transport": "transport infrastructure issue",
            "power": "power supply problem",
            "public_safety": "public safety concern"
        }
        
        explanations.append(category_names.get(category, category.replace("_", " ")))
        
        # Add severity context
        max_severity = max(c.severity_score or 0.0 for c in complaints)
        if max_severity >= 0.8:
            explanations.append("critical severity")
        elif max_severity >= 0.6:
            explanations.append("high priority")
        
        return ", ".join(explanations) + "."


"""
Dashboard Service - Dashboard data and analytics
"""
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import Optional, List, Dict, Any
from datetime import datetime, timedelta

from app.models.complaint import Complaint, IncidentCluster
from app.schemas.dashboard import (
    DashboardOverview, RiskHeatmap, EscalationPrediction,
    VulnerablePopulationReport, HumanImpactSimulation
)
from app.ml.simulation import HumanImpactSimulator


class DashboardService:
    """Service for dashboard operations"""
    
    def __init__(self, db: Session):
        self.db = db
        self.simulator = HumanImpactSimulator()
    
    async def get_overview(
        self,
        ward: Optional[str] = None,
        district: Optional[str] = None,
        days: int = 7
    ) -> DashboardOverview:
        """Get dashboard overview"""
        cutoff_date = datetime.now() - timedelta(days=days)
        query = self.db.query(Complaint).filter(Complaint.reported_at >= cutoff_date)
        
        if ward:
            query = query.filter(Complaint.location_ward == ward)
        if district:
            query = query.filter(Complaint.location_district == district)
        
        total_complaints = query.count()
        critical_incidents = query.filter(Complaint.risk_level == "critical").count()
        high_priority = query.filter(Complaint.risk_level == "high").count()
        
        resolved_today = query.filter(
            Complaint.status == "resolved",
            Complaint.resolved_at >= datetime.now().replace(hour=0, minute=0, second=0)
        ).count()
        
        avg_resolution = self.db.query(
            func.avg(Complaint.duration_unresolved_hours)
        ).filter(
            Complaint.status == "resolved",
            Complaint.resolved_at >= cutoff_date
        ).scalar() or 0.0
        
        vulnerable_affected = query.filter(Complaint.vulnerable_population == True).count()
        
        # Top categories
        top_categories = self.db.query(
            Complaint.service_category,
            func.count(Complaint.id).label('count')
        ).filter(
            Complaint.reported_at >= cutoff_date
        ).group_by(Complaint.service_category).order_by(desc('count')).limit(5).all()
        
        # Recent critical alerts
        recent_critical = query.filter(
            Complaint.risk_level == "critical"
        ).order_by(desc(Complaint.reported_at)).limit(10).all()
        
        return DashboardOverview(
            total_complaints=total_complaints,
            critical_incidents=critical_incidents,
            high_priority_incidents=high_priority,
            resolved_today=resolved_today,
            avg_resolution_time_hours=float(avg_resolution),
            vulnerable_population_affected=vulnerable_affected,
            top_categories=[{"category": cat, "count": cnt} for cat, cnt in top_categories],
            recent_critical_alerts=[
                {
                    "id": c.id,
                    "text": c.complaint_text[:100],
                    "ward": c.location_ward,
                    "severity": c.severity_score
                }
                for c in recent_critical
            ]
        )
    
    async def get_risk_heatmap(
        self,
        district: Optional[str] = None,
        category: Optional[str] = None
    ) -> RiskHeatmap:
        """Get ward-level risk heatmap"""
        query = self.db.query(Complaint)
        
        if district:
            query = query.filter(Complaint.location_district == district)
        if category:
            query = query.filter(Complaint.service_category == category)
        
        # Aggregate by ward
        ward_data = self.db.query(
            Complaint.location_ward,
            func.avg(Complaint.severity_score).label('avg_risk'),
            func.max(Complaint.severity_score).label('max_risk'),
            func.count(Complaint.id).label('count')
        ).filter(
            Complaint.location_ward.isnot(None)
        )
        
        if district:
            ward_data = ward_data.filter(Complaint.location_district == district)
        if category:
            ward_data = ward_data.filter(Complaint.service_category == category)
        
        ward_data = ward_data.group_by(Complaint.location_ward).all()
        
        wards = [
            {
                "ward_id": ward,
                "ward_name": ward,
                "risk_score": float(avg_risk),
                "max_risk": float(max_risk),
                "complaint_count": count
            }
            for ward, avg_risk, max_risk, count in ward_data
        ]
        
        return RiskHeatmap(wards=wards)
    
    async def get_escalation_predictions(
        self,
        hours_ahead: int = 48,
        min_risk: float = 0.5
    ) -> List[EscalationPrediction]:
        """Get issues likely to escalate"""
        # Get active clusters
        clusters = self.db.query(IncidentCluster).filter(
            IncidentCluster.status == "active",
            IncidentCluster.max_severity_score >= min_risk
        ).all()
        
        predictions = []
        for cluster in clusters:
            # Simple escalation prediction based on trends
            escalation_prob = min(0.9, cluster.max_severity_score + 0.1)
            predicted_severity = min(1.0, cluster.max_severity_score * 1.2)
            
            predictions.append(EscalationPrediction(
                cluster_id=cluster.id,
                cluster_name=cluster.cluster_name,
                current_severity=cluster.max_severity_score,
                predicted_severity=predicted_severity,
                escalation_probability=escalation_prob,
                estimated_impact_increase=f"{int(cluster.total_affected_estimate * 1.3)} people",
                time_to_escalation_hours=24.0,
                recommended_action="Immediate intervention required"
            ))
        
        return sorted(predictions, key=lambda x: x.escalation_probability, reverse=True)
    
    async def get_vulnerable_population_report(
        self,
        district: Optional[str] = None
    ) -> VulnerablePopulationReport:
        """Get vulnerable population report"""
        query = self.db.query(Complaint).filter(Complaint.vulnerable_population == True)
        
        if district:
            query = query.filter(Complaint.location_district == district)
        
        total_affected = query.count()
        elderly_affected = query.filter(Complaint.elderly_density > 0.3).count()
        low_income_affected = query.filter(Complaint.low_income_area == True).count()
        
        # By category
        by_category = self.db.query(
            Complaint.service_category,
            func.count(Complaint.id).label('count')
        ).filter(
            Complaint.vulnerable_population == True
        )
        if district:
            by_category = by_category.filter(Complaint.location_district == district)
        by_category = by_category.group_by(Complaint.service_category).all()
        
        # Top affected wards
        top_wards = self.db.query(
            Complaint.location_ward,
            func.count(Complaint.id).label('count')
        ).filter(
            Complaint.vulnerable_population == True
        )
        if district:
            top_wards = top_wards.filter(Complaint.location_district == district)
        top_wards = top_wards.group_by(Complaint.location_ward).order_by(desc('count')).limit(10).all()
        
        return VulnerablePopulationReport(
            total_affected=total_affected,
            elderly_affected=elderly_affected,
            low_income_areas_affected=low_income_affected,
            incidents_by_category=[{"category": cat, "count": cnt} for cat, cnt in by_category],
            top_affected_wards=[{"ward": ward, "count": cnt} for ward, cnt in top_wards]
        )
    
    async def get_human_impact_simulation(
        self,
        cluster_id: int,
        hours_ahead: int = 72
    ) -> HumanImpactSimulation:
        """Get human impact simulation for cluster"""
        cluster = self.db.query(IncidentCluster).filter(IncidentCluster.id == cluster_id).first()
        if not cluster:
            raise ValueError("Cluster not found")
        
        simulation = await self.simulator.simulate(cluster, hours_ahead)
        return simulation


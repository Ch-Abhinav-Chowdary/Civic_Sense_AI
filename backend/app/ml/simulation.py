"""
Human Impact Simulation Engine
"""
from typing import Dict, Any, List
from app.models.complaint import IncidentCluster
from datetime import datetime, timedelta


class HumanImpactSimulator:
    """Risk simulation and consequence visualization"""
    
    def __init__(self):
        """Initialize simulator"""
        pass
    
    async def simulate(
        self,
        cluster: IncidentCluster,
        hours_ahead: int = 72
    ) -> Dict[str, Any]:
        """Simulate human impact escalation"""
        current_state = {
            "severity_score": cluster.max_severity_score,
            "affected_count": cluster.total_affected_estimate,
            "duration_hours": cluster.duration_unresolved_hours,
            "risk_level": self._get_risk_level(cluster.max_severity_score)
        }
        
        # Generate timeline
        timeline = []
        time_points = [0, 12, 24, 48, hours_ahead]
        
        for hours in time_points:
            if hours > hours_ahead:
                continue
            
            # Simple escalation model
            escalation_factor = 1.0 + (hours / 100.0)  # Gradual increase
            predicted_severity = min(1.0, cluster.max_severity_score * escalation_factor)
            predicted_affected = int(cluster.total_affected_estimate * escalation_factor)
            
            # Confidence decreases with time
            confidence = max(0.5, 1.0 - (hours / 200.0))
            
            timeline.append({
                "hours_ahead": hours,
                "risk_level": self._get_risk_level(predicted_severity),
                "predicted_severity": round(predicted_severity, 3),
                "estimated_affected": predicted_affected,
                "confidence": round(confidence, 2)
            })
        
        # Worst case scenario
        worst_case = {
            "severity_score": min(1.0, cluster.max_severity_score * 1.5),
            "affected_count": int(cluster.total_affected_estimate * 1.5),
            "risk_level": "critical",
            "description": "If no action taken, severity could escalate significantly"
        }
        
        # Recommended actions
        recommended_actions = []
        if cluster.max_severity_score >= 0.7:
            recommended_actions.append("Immediate intervention required")
        if cluster.vulnerable_population_affected:
            recommended_actions.append("Prioritize vulnerable population support")
        if "health" in cluster.service_category.lower() or cluster.health_risk_keywords:
            recommended_actions.append("Coordinate with health department")
        recommended_actions.append("Deploy field team for assessment")
        recommended_actions.append("Set up temporary relief measures if needed")
        
        return {
            "cluster_id": cluster.id,
            "current_state": current_state,
            "simulation_timeline": timeline,
            "worst_case_scenario": worst_case,
            "recommended_actions": recommended_actions
        }
    
    def _get_risk_level(self, score: float) -> str:
        """Convert score to risk level"""
        if score >= 0.8:
            return "critical"
        elif score >= 0.6:
            return "high"
        elif score >= 0.4:
            return "medium"
        else:
            return "low"


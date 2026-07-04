"""
AI Explanation Generator
"""
from typing import Dict, Any
from app.models.complaint import IncidentCluster


class AIExplainer:
    """Generate explainable AI explanations"""
    
    def __init__(self):
        """Initialize explainer"""
        # In production, could use Azure OpenAI for natural language generation
        pass
    
    async def explain(self, cluster: IncidentCluster) -> Dict[str, Any]:
        """Generate explanation for why incident is urgent"""
        key_factors = []
        urgency_reasoning = []
        human_impact_summary = ""
        
        # Analyze factors
        if cluster.max_severity_score >= 0.8:
            key_factors.append("Critical severity score")
            urgency_reasoning.append("Severity exceeds critical threshold")
        
        if cluster.complaint_count >= 50:
            key_factors.append(f"{cluster.complaint_count} related complaints")
            urgency_reasoning.append("Large number of people affected")
        
        if cluster.duration_unresolved_hours >= 72:
            days = int(cluster.duration_unresolved_hours / 24)
            key_factors.append(f"Unresolved for {days} days")
            urgency_reasoning.append("Extended duration increases risk")
        
        if cluster.vulnerable_population_affected:
            key_factors.append("Vulnerable population affected")
            urgency_reasoning.append("Higher risk to vulnerable communities")
        
        if cluster.proximity_to_critical_infrastructure:
            key_factors.append("Near critical infrastructure")
            urgency_reasoning.append("Potential impact on essential services")
        
        if cluster.health_risk_keywords:
            key_factors.append("Health risk indicators detected")
            urgency_reasoning.append("Public health implications")
        
        # Generate explanation text
        explanation_parts = [
            f"This incident in {cluster.primary_location_ward or cluster.primary_location_city}",
            f"has been ranked as high priority due to:"
        ]
        
        for i, factor in enumerate(key_factors[:5], 1):
            explanation_parts.append(f"{i}. {factor}")
        
        explanation_text = " ".join(explanation_parts) + "."
        
        # Human impact summary
        human_impact_summary = (
            f"Estimated {cluster.total_affected_estimate} people affected. "
            f"Severity score: {cluster.max_severity_score:.2f}. "
            f"Human harm score: {cluster.max_human_harm_score:.2f}."
        )
        
        return {
            "explanation_text": explanation_text,
            "key_factors": key_factors,
            "urgency_reasoning": ". ".join(urgency_reasoning),
            "human_impact_summary": human_impact_summary
        }


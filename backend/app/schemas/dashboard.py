"""
Dashboard Pydantic schemas
"""
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class DashboardOverview(BaseModel):
    """Dashboard overview metrics"""
    total_complaints: int
    critical_incidents: int
    high_priority_incidents: int
    resolved_today: int
    avg_resolution_time_hours: float
    vulnerable_population_affected: int
    top_categories: List[Dict[str, Any]]
    recent_critical_alerts: List[Dict[str, Any]]


class RiskHeatmap(BaseModel):
    """Risk heatmap data"""
    wards: List[Dict[str, Any]]  # {ward_id, ward_name, risk_score, complaint_count}


class EscalationPrediction(BaseModel):
    """Escalation prediction"""
    cluster_id: int
    cluster_name: str
    current_severity: float
    predicted_severity: float
    escalation_probability: float
    estimated_impact_increase: str
    time_to_escalation_hours: float
    recommended_action: str


class VulnerablePopulationReport(BaseModel):
    """Vulnerable population report"""
    total_affected: int
    elderly_affected: int
    low_income_areas_affected: int
    incidents_by_category: List[Dict[str, Any]]
    top_affected_wards: List[Dict[str, Any]]


class HumanImpactSimulation(BaseModel):
    """Human impact simulation result"""
    cluster_id: int
    current_state: Dict[str, Any]
    simulation_timeline: List[Dict[str, Any]]  # {hours_ahead, risk_level, estimated_affected, confidence}
    worst_case_scenario: Dict[str, Any]
    recommended_actions: List[str]


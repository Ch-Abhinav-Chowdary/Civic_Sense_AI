"""
ML/AI Pydantic schemas
"""
from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class ClassificationRequest(BaseModel):
    """Complaint classification request"""
    complaint_text: str
    language: str = "en"


class ClassificationResponse(BaseModel):
    """Complaint classification response"""
    service_category: str
    confidence: float
    alternative_categories: Optional[List[Dict[str, Any]]] = None


class SeverityScoringRequest(BaseModel):
    """Severity scoring request"""
    complaint_text: str
    service_category: str
    location_ward: Optional[str] = None
    location_city: Optional[str] = None
    duration_unresolved_hours: float = 0.0
    complaint_count: int = 1
    vulnerable_population: bool = False
    proximity_to_hospital: Optional[float] = None
    proximity_to_school: Optional[float] = None
    health_risk_keywords: Optional[List[str]] = None


class SeverityScoringResponse(BaseModel):
    """Severity scoring response"""
    severity_score: float
    human_harm_score: float
    risk_level: str  # critical, high, medium, low
    contributing_factors: Dict[str, Any]
    explanation: str


class ExplanationRequest(BaseModel):
    """AI explanation request"""
    cluster_id: int
    include_simulation: bool = False


class ExplanationResponse(BaseModel):
    """AI explanation response"""
    explanation_text: str
    key_factors: List[str]
    urgency_reasoning: str
    human_impact_summary: str
    simulation: Optional[Dict[str, Any]] = None


"""
Complaint Pydantic schemas
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class ComplaintCreate(BaseModel):
    """Schema for creating a complaint"""
    complaint_text: str
    service_category: Optional[str] = None
    location_ward: Optional[str] = None
    location_city: Optional[str] = None
    location_district: Optional[str] = None
    location_lat: Optional[float] = None
    location_lon: Optional[float] = None
    source_channel: str
    source_id: Optional[str] = None
    language: str = "en"
    vulnerable_population: bool = False
    media_attachments: Optional[List[str]] = None
    raw_data: Optional[Dict[str, Any]] = None


class ComplaintUpdate(BaseModel):
    """Schema for updating a complaint"""
    status: Optional[str] = None
    resolution_notes: Optional[str] = None
    resolved_at: Optional[datetime] = None


class ComplaintResponse(BaseModel):
    """Schema for complaint response"""
    id: int
    complaint_text: str
    service_category: Optional[str]
    location_ward: Optional[str]
    location_city: Optional[str]
    location_district: Optional[str]
    location_lat: Optional[float]
    location_lon: Optional[float]
    source_channel: str
    language: str
    reported_at: datetime
    duration_unresolved_hours: float
    vulnerable_population: bool
    severity_score: float
    human_harm_score: float
    risk_level: Optional[str]
    incident_cluster_id: Optional[int]
    status: str
    created_at: datetime
    
    model_config = {"from_attributes": True}


class IncidentClusterResponse(BaseModel):
    """Schema for incident cluster response"""
    id: int
    cluster_name: str
    service_category: str
    primary_location_ward: Optional[str]
    primary_location_city: Optional[str]
    primary_location_district: Optional[str]
    complaint_count: int
    total_affected_estimate: int
    max_severity_score: float
    avg_severity_score: float
    max_human_harm_score: float
    first_reported_at: datetime
    last_reported_at: datetime
    duration_unresolved_hours: float
    vulnerable_population_affected: bool
    status: str
    priority_rank: Optional[int]
    ai_explanation: Optional[str]
    complaints: List[ComplaintResponse] = []
    
    model_config = {"from_attributes": True}


class ComplaintListResponse(BaseModel):
    """Schema for paginated complaint list"""
    total: int
    skip: int
    limit: int
    complaints: List[ComplaintResponse]


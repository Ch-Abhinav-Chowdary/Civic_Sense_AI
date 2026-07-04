"""
Complaint and Incident data models
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, JSON, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
from datetime import datetime
from typing import Optional, Dict, Any


class Complaint(Base):
    """Complaint model"""
    __tablename__ = "complaints"
    
    id = Column(Integer, primary_key=True, index=True)
    complaint_text = Column(Text, nullable=False)
    service_category = Column(String(100))  # water, health, roads, sanitation, etc.
    location_ward = Column(String(50))
    location_city = Column(String(100))
    location_district = Column(String(100))
    location_lat = Column(Float, nullable=True)
    location_lon = Column(Float, nullable=True)
    
    # Source information
    source_channel = Column(String(50))  # twitter, whatsapp, portal, call_center
    source_id = Column(String(200))  # Original ID from source platform
    language = Column(String(10), default="en")
    
    # Timing
    reported_at = Column(DateTime, default=func.now())
    duration_unresolved_hours = Column(Float, default=0.0)
    
    # Vulnerability indicators
    vulnerable_population = Column(Boolean, default=False)
    elderly_density = Column(Float, default=0.0)
    low_income_area = Column(Boolean, default=False)
    proximity_to_hospital = Column(Float, nullable=True)  # km
    proximity_to_school = Column(Float, nullable=True)  # km
    
    # AI Processing
    classification_confidence = Column(Float, nullable=True)
    severity_score = Column(Float, default=0.0)
    human_harm_score = Column(Float, default=0.0)
    risk_level = Column(String(20))  # critical, high, medium, low
    
    # Clustering
    incident_cluster_id = Column(Integer, ForeignKey("incident_clusters.id"), nullable=True)
    
    # Media
    media_attachments = Column(JSON, nullable=True)  # URLs or file paths
    
    # Status
    status = Column(String(20), default="pending")  # pending, in_progress, resolved, closed
    resolved_at = Column(DateTime, nullable=True)
    resolution_notes = Column(Text, nullable=True)
    
    # Metadata
    raw_data = Column(JSON, nullable=True)  # Original unstructured data
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    cluster = relationship("IncidentCluster", back_populates="complaints")


class IncidentCluster(Base):
    """Incident cluster model - groups related complaints"""
    __tablename__ = "incident_clusters"
    
    id = Column(Integer, primary_key=True, index=True)
    cluster_name = Column(String(200))
    service_category = Column(String(100))
    
    # Location (aggregated)
    primary_location_ward = Column(String(50))
    primary_location_city = Column(String(100))
    primary_location_district = Column(String(100))
    location_centroid_lat = Column(Float, nullable=True)
    location_centroid_lon = Column(Float, nullable=True)
    
    # Aggregated metrics
    complaint_count = Column(Integer, default=1)
    total_affected_estimate = Column(Integer, default=0)
    max_severity_score = Column(Float, default=0.0)
    avg_severity_score = Column(Float, default=0.0)
    max_human_harm_score = Column(Float, default=0.0)
    
    # Timing
    first_reported_at = Column(DateTime, default=func.now())
    last_reported_at = Column(DateTime, default=func.now())
    duration_unresolved_hours = Column(Float, default=0.0)
    
    # Risk indicators
    health_risk_keywords = Column(JSON, nullable=True)
    vulnerable_population_affected = Column(Boolean, default=False)
    proximity_to_critical_infrastructure = Column(Boolean, default=False)
    
    # Status
    status = Column(String(20), default="active")  # active, resolved, escalated
    priority_rank = Column(Integer, nullable=True)
    
    # AI Explanation
    ai_explanation = Column(Text, nullable=True)  # "Why this is urgent"
    
    # Metadata
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # Relationships
    complaints = relationship("Complaint", back_populates="cluster")


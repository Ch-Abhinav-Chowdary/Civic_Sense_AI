"""
Ingestion Pydantic schemas
"""
from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class TwitterIngestionRequest(BaseModel):
    """Twitter/X ingestion request"""
    tweets: List[Dict[str, Any]]  # Raw tweet data
    keywords: Optional[List[str]] = None
    geo_bounds: Optional[Dict[str, float]] = None


class WhatsAppIngestionRequest(BaseModel):
    """WhatsApp ingestion request"""
    message_text: str
    sender_phone: str
    timestamp: str
    location: Optional[Dict[str, float]] = None
    media_urls: Optional[List[str]] = None


class PortalIngestionRequest(BaseModel):
    """Government portal ingestion request"""
    complaints: List[Dict[str, Any]]  # CSV rows or API response items
    source_portal: str
    format: str = "json"  # json, csv


class CallCenterIngestionRequest(BaseModel):
    """Call center transcript ingestion request"""
    transcript_text: str
    call_id: str
    caller_phone: Optional[str] = None
    timestamp: str
    duration_seconds: Optional[int] = None


class IngestionResponse(BaseModel):
    """Ingestion response"""
    success: bool
    complaints_created: int
    complaints_processed: int
    errors: Optional[List[str]] = None
    message: str


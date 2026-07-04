"""
Multi-channel ingestion API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.ingestion import (
    TwitterIngestionRequest, WhatsAppIngestionRequest,
    PortalIngestionRequest, CallCenterIngestionRequest,
    IngestionResponse
)
from app.services.ingestion_service import IngestionService

router = APIRouter()


@router.post("/twitter", response_model=IngestionResponse)
async def ingest_twitter(
    request: TwitterIngestionRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """Ingest complaints from Twitter/X"""
    service = IngestionService(db)
    return await service.ingest_twitter(request, background_tasks)


@router.post("/whatsapp", response_model=IngestionResponse)
async def ingest_whatsapp(
    request: WhatsAppIngestionRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """Ingest complaints from WhatsApp"""
    service = IngestionService(db)
    return await service.ingest_whatsapp(request, background_tasks)


@router.post("/portal", response_model=IngestionResponse)
async def ingest_portal(
    request: PortalIngestionRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """Ingest complaints from government portal (CSV/API)"""
    service = IngestionService(db)
    return await service.ingest_portal(request, background_tasks)


@router.post("/call-center", response_model=IngestionResponse)
async def ingest_call_center(
    request: CallCenterIngestionRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """Ingest complaints from call center transcripts"""
    service = IngestionService(db)
    return await service.ingest_call_center(request, background_tasks)


@router.post("/batch")
async def ingest_batch(
    complaints: List[dict],
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """Batch ingest complaints from any source"""
    service = IngestionService(db)
    return await service.ingest_batch(complaints, background_tasks)


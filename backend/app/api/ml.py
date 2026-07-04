"""
ML/AI API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.ml import (
    ClassificationRequest, ClassificationResponse,
    SeverityScoringRequest, SeverityScoringResponse,
    ExplanationRequest, ExplanationResponse
)
from app.services.ml_service import MLService

router = APIRouter()


@router.post("/classify", response_model=ClassificationResponse)
async def classify_complaint(
    request: ClassificationRequest,
    db: Session = Depends(get_db)
):
    """Classify a complaint into service categories"""
    service = MLService(db)
    return await service.classify_complaint(request)


@router.post("/score-severity", response_model=SeverityScoringResponse)
async def score_severity(
    request: SeverityScoringRequest,
    db: Session = Depends(get_db)
):
    """Calculate severity and human harm score"""
    service = MLService(db)
    return await service.score_severity(request)


@router.post("/explain", response_model=ExplanationResponse)
async def explain_priority(
    request: ExplanationRequest,
    db: Session = Depends(get_db)
):
    """Generate AI explanation for why an incident is urgent"""
    service = MLService(db)
    return await service.explain_priority(request)


@router.post("/cluster")
async def cluster_complaints(
    complaint_ids: List[int],
    db: Session = Depends(get_db)
):
    """Cluster related complaints into incidents"""
    service = MLService(db)
    return await service.cluster_complaints(complaint_ids)


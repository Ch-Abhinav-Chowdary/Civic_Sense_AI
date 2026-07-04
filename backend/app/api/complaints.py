"""
Complaints API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.core.database import get_db
from app.models.complaint import Complaint, IncidentCluster
from app.schemas.complaint import (
    ComplaintCreate, ComplaintResponse, IncidentClusterResponse,
    ComplaintUpdate, ComplaintListResponse
)
from app.services.complaint_service import ComplaintService

router = APIRouter()


@router.post("/", response_model=ComplaintResponse)
async def create_complaint(
    complaint: ComplaintCreate,
    db: Session = Depends(get_db)
):
    """Create a new complaint"""
    service = ComplaintService(db)
    return await service.create_complaint(complaint)


@router.get("/", response_model=ComplaintListResponse)
async def list_complaints(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    category: Optional[str] = None,
    ward: Optional[str] = None,
    status: Optional[str] = None,
    min_severity: Optional[float] = Query(None, ge=0.0, le=1.0),
    db: Session = Depends(get_db)
):
    """List complaints with filters"""
    service = ComplaintService(db)
    return await service.list_complaints(
        skip=skip,
        limit=limit,
        category=category,
        ward=ward,
        status=status,
        min_severity=min_severity
    )


# IMPORTANT: More specific routes must come BEFORE parameterized routes
@router.get("/clusters", response_model=List[IncidentClusterResponse])
async def list_incident_clusters(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    min_severity: Optional[float] = Query(None, ge=0.0, le=1.0),
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """List incident clusters (prioritized)"""
    service = ComplaintService(db)
    return await service.list_incident_clusters(
        skip=skip,
        limit=limit,
        min_severity=min_severity,
        status=status
    )


@router.post("/clusters/generate")
async def generate_clusters(
    min_severity: float = Query(0.3, ge=0.0, le=1.0),
    db: Session = Depends(get_db)
):
    """Generate clusters from existing unclustered complaints"""
    from app.services.cluster_service import ClusterService
    service = ClusterService(db)
    clusters_created = await service.create_clusters_from_complaints(min_severity=min_severity)
    return {
        "message": f"Created {clusters_created} new clusters",
        "clusters_created": clusters_created
    }


@router.get("/clusters/{cluster_id}", response_model=IncidentClusterResponse)
async def get_incident_cluster(
    cluster_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific incident cluster with all complaints"""
    service = ComplaintService(db)
    cluster = await service.get_incident_cluster(cluster_id)
    if not cluster:
        raise HTTPException(status_code=404, detail="Incident cluster not found")
    return cluster


@router.get("/{complaint_id}", response_model=ComplaintResponse)
async def get_complaint(
    complaint_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific complaint"""
    service = ComplaintService(db)
    complaint = await service.get_complaint(complaint_id)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return complaint


@router.put("/{complaint_id}", response_model=ComplaintResponse)
async def update_complaint(
    complaint_id: int,
    complaint_update: ComplaintUpdate,
    db: Session = Depends(get_db)
):
    """Update a complaint"""
    service = ComplaintService(db)
    complaint = await service.update_complaint(complaint_id, complaint_update)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return complaint


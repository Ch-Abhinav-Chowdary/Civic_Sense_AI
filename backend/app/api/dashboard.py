"""
Dashboard API endpoints
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime, timedelta

from app.core.database import get_db
from app.schemas.dashboard import (
    DashboardOverview, RiskHeatmap, EscalationPrediction,
    VulnerablePopulationReport
)
from app.services.dashboard_service import DashboardService

router = APIRouter()


@router.get("/overview", response_model=DashboardOverview)
async def get_dashboard_overview(
    ward: Optional[str] = None,
    district: Optional[str] = None,
    days: int = Query(7, ge=1, le=90),
    db: Session = Depends(get_db)
):
    """Get dashboard overview with key metrics"""
    service = DashboardService(db)
    return await service.get_overview(ward=ward, district=district, days=days)


@router.get("/risk-heatmap", response_model=RiskHeatmap)
async def get_risk_heatmap(
    district: Optional[str] = None,
    category: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get ward-level risk heatmap"""
    service = DashboardService(db)
    return await service.get_risk_heatmap(district=district, category=category)


@router.get("/escalation-predictions", response_model=List[EscalationPrediction])
async def get_escalation_predictions(
    hours_ahead: int = Query(48, ge=1, le=168),
    min_risk: float = Query(0.5, ge=0.0, le=1.0),
    db: Session = Depends(get_db)
):
    """Get issues likely to escalate in next N hours"""
    service = DashboardService(db)
    return await service.get_escalation_predictions(
        hours_ahead=hours_ahead,
        min_risk=min_risk
    )


@router.get("/vulnerable-populations", response_model=VulnerablePopulationReport)
async def get_vulnerable_population_report(
    district: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get report on complaints affecting vulnerable populations"""
    service = DashboardService(db)
    return await service.get_vulnerable_population_report(district=district)


@router.get("/human-impact-simulation/{cluster_id}")
async def get_human_impact_simulation(
    cluster_id: int,
    hours_ahead: int = Query(72, ge=1, le=168),
    db: Session = Depends(get_db)
):
    """Get human impact simulation for an incident cluster"""
    service = DashboardService(db)
    return await service.get_human_impact_simulation(
        cluster_id=cluster_id,
        hours_ahead=hours_ahead
    )


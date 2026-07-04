"""
Human Impact Simulation API
Provides rule-based simulations and risk estimations (NOT predictions)
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import Dict, Any, List, Optional
from pydantic import BaseModel
from datetime import datetime, timedelta

from app.core.database import get_db
from app.models.complaint import Complaint, IncidentCluster

router = APIRouter()


class ImpactSimulationRequest(BaseModel):
    """Request model for impact simulation"""
    incident_id: Optional[str] = None
    cluster_id: Optional[int] = None
    time_window: str = "48h"  # e.g., "24h", "48h", "72h", "1w"
    include_historical: bool = True


class ImpactSimulationResponse(BaseModel):
    """Response model for impact simulation"""
    risk_increase: str  # "low", "medium", "high", "critical"
    affected_population: int
    confidence: float
    explanation: List[str]
    timeline: List[Dict[str, Any]]
    historical_correlations: Optional[List[Dict[str, Any]]] = None
    mitigation_suggestions: Optional[List[str]] = None


@router.post("/impact", response_model=ImpactSimulationResponse)
async def simulate_impact(
    request: ImpactSimulationRequest,
    db: Session = Depends(get_db)
) -> ImpactSimulationResponse:
    """
    Simulate human impact based on incident/cluster data.
    Uses rule-based simulation and historical trends (NOT ML predictions).
    """
    try:
        # Parse time window
        hours = _parse_time_window(request.time_window)
        
        # Get incident data
        if request.cluster_id:
            cluster = db.query(IncidentCluster).filter(
                IncidentCluster.id == request.cluster_id
            ).first()
            if not cluster:
                raise HTTPException(status_code=404, detail="Cluster not found")
            
            # Get complaints in cluster
            complaints = db.query(Complaint).filter(
                Complaint.incident_cluster_id == request.cluster_id
            ).all()
            
            base_severity = cluster.max_severity_score or 0.5
            category = cluster.service_category or "other"
            location = {
                "ward": cluster.primary_location_ward,
                "city": cluster.primary_location_city,
                "district": cluster.primary_location_district
            }
        elif request.incident_id:
            # For individual incidents, treat as single-item cluster
            # Handle both "INC123" format and plain integer
            try:
                if request.incident_id.startswith("INC"):
                    complaint_id = int(request.incident_id.replace("INC", ""))
                else:
                    complaint_id = int(request.incident_id)
            except ValueError:
                raise HTTPException(status_code=400, detail="Invalid incident_id format")
            
            complaint = db.query(Complaint).filter(
                Complaint.id == complaint_id
            ).first()
            if not complaint:
                raise HTTPException(status_code=404, detail="Incident not found")
            
            base_severity = complaint.severity_score or 0.5
            category = complaint.service_category or "other"
            location = {
                "ward": complaint.location_ward,
                "city": complaint.location_city,
                "district": complaint.location_district
            }
            complaints = [complaint]
        else:
            raise HTTPException(
                status_code=400, 
                detail="Either incident_id or cluster_id must be provided"
            )
        
        # Rule-based simulation
        simulation = _simulate_impact(
            base_severity=base_severity,
            category=category,
            location=location,
            hours=hours,
            complaint_count=len(complaints),
            complaints=complaints
        )
        
        # Historical correlations (if requested)
        historical = None
        if request.include_historical:
            historical = _get_historical_correlations(
                db=db,
                category=category,
                location=location
            )
        
        # Generate explanation
        explanation = _generate_explanation(
            simulation=simulation,
            category=category,
            location=location,
            historical=historical
        )
        
        # Mitigation suggestions
        mitigation = _get_mitigation_suggestions(
            category=category,
            risk_level=simulation["risk_increase"]
        )
        
        return ImpactSimulationResponse(
            risk_increase=simulation["risk_increase"],
            affected_population=simulation["affected_population"],
            confidence=simulation["confidence"],
            explanation=explanation,
            timeline=simulation["timeline"],
            historical_correlations=historical,
            mitigation_suggestions=mitigation
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Simulation error: {str(e)}")


def _parse_time_window(time_window: str) -> int:
    """Parse time window string to hours"""
    time_window = time_window.lower().strip()
    
    if time_window.endswith('h'):
        return int(time_window[:-1])
    elif time_window.endswith('d'):
        return int(time_window[:-1]) * 24
    elif time_window.endswith('w'):
        return int(time_window[:-1]) * 168  # 7 days
    else:
        return 48  # Default to 48 hours


def _simulate_impact(
    base_severity: float,
    category: str,
    location: Dict[str, Any],
    hours: int,
    complaint_count: int,
    complaints: List[Complaint]
) -> Dict[str, Any]:
    """
    Rule-based impact simulation.
    NOT a prediction - based on historical patterns and risk factors.
    """
    # Base affected population calculation
    base_population = 100 * complaint_count
    
    # Severity multiplier
    if base_severity >= 0.8:
        severity_multiplier = 3.0
    elif base_severity >= 0.6:
        severity_multiplier = 2.0
    elif base_severity >= 0.4:
        severity_multiplier = 1.5
    else:
        severity_multiplier = 1.0
    
    # Category-specific multipliers
    category_multipliers = {
        "water_supply": 2.5,
        "healthcare": 3.0,
        "sanitation": 2.8,
        "roads_transport": 1.8,
        "power": 2.2,
        "public_safety": 2.5,
        "education": 1.5,
        "housing": 1.8
    }
    category_mult = category_multipliers.get(category, 1.5)
    
    # Time-based escalation
    time_multiplier = 1.0 + (hours / 168) * 0.5  # Escalates over time
    
    # Calculate affected population
    affected_population = int(
        base_population * severity_multiplier * category_mult * time_multiplier
    )
    
    # Risk increase calculation
    risk_score = base_severity * (1 + hours / 72) * category_mult
    
    if risk_score >= 0.8:
        risk_increase = "critical"
    elif risk_score >= 0.6:
        risk_increase = "high"
    elif risk_score >= 0.4:
        risk_increase = "medium"
    else:
        risk_increase = "low"
    
    # Confidence calculation (based on data quality)
    confidence = 0.7  # Base confidence
    if complaint_count > 5:
        confidence += 0.1
    if location.get("ward"):
        confidence += 0.05
    if location.get("city"):
        confidence += 0.05
    confidence = min(confidence, 0.95)  # Cap at 95%
    
    # Generate timeline
    timeline = _generate_timeline(
        base_severity=base_severity,
        hours=hours,
        affected_population=affected_population,
        risk_increase=risk_increase
    )
    
    return {
        "risk_increase": risk_increase,
        "affected_population": affected_population,
        "confidence": round(confidence, 2),
        "timeline": timeline
    }


def _generate_timeline(
    base_severity: float,
    hours: int,
    affected_population: int,
    risk_increase: str
) -> List[Dict[str, Any]]:
    """Generate timeline of projected impact"""
    timeline = []
    steps = min(hours // 12, 8)  # Max 8 steps
    
    for i in range(steps + 1):
        hours_ahead = i * (hours // steps) if steps > 0 else 0
        escalation_factor = 1.0 + (hours_ahead / hours) * 0.3
        
        projected_population = int(affected_population * escalation_factor)
        
        # Risk level progression
        if hours_ahead < hours * 0.3:
            risk_level = risk_increase
        elif hours_ahead < hours * 0.6:
            if risk_increase == "low":
                risk_level = "medium"
            elif risk_increase == "medium":
                risk_level = "high"
            else:
                risk_level = risk_increase
        else:
            if risk_increase in ["low", "medium"]:
                risk_level = "high"
            else:
                risk_level = "critical"
        
        timeline.append({
            "hours_ahead": hours_ahead,
            "affected_population": projected_population,
            "risk_level": risk_level,
            "confidence": max(0.6, 0.95 - (hours_ahead / hours) * 0.2)
        })
    
    return timeline


def _get_historical_correlations(
    db: Session,
    category: str,
    location: Dict[str, Any]
) -> List[Dict[str, Any]]:
    """Get historical correlations for similar incidents"""
    correlations = []
    
    # Look for similar incidents in the past 90 days
    cutoff_date = datetime.now() - timedelta(days=90)
    
    similar_complaints = db.query(Complaint).filter(
        Complaint.service_category == category,
        Complaint.reported_at >= cutoff_date
    ).all()
    
    if location.get("ward"):
        ward_complaints = [c for c in similar_complaints if c.location_ward == location["ward"]]
        if ward_complaints:
            correlations.append({
                "type": "ward_history",
                "description": f"Similar incidents in {location['ward']}",
                "count": len(ward_complaints),
                "avg_severity": sum(c.severity_score or 0 for c in ward_complaints) / len(ward_complaints)
            })
    
    if location.get("city"):
        city_complaints = [c for c in similar_complaints if c.location_city == location["city"]]
        if city_complaints:
            correlations.append({
                "type": "city_history",
                "description": f"Similar incidents in {location['city']}",
                "count": len(city_complaints),
                "avg_severity": sum(c.severity_score or 0 for c in city_complaints) / len(city_complaints)
            })
    
    # Category-specific correlations
    category_correlations = {
        "sanitation": {
            "description": "Historical dengue correlation detected",
            "confidence": 0.75
        },
        "water_supply": {
            "description": "Water-borne disease risk pattern",
            "confidence": 0.70
        },
        "healthcare": {
            "description": "Healthcare access impact pattern",
            "confidence": 0.80
        }
    }
    
    if category in category_correlations:
        correlations.append(category_correlations[category])
    
    return correlations


def _generate_explanation(
    simulation: Dict[str, Any],
    category: str,
    location: Dict[str, Any],
    historical: Optional[List[Dict[str, Any]]]
) -> List[str]:
    """Generate human-readable explanation"""
    explanation = []
    
    # Category-based explanations
    category_explanations = {
        "sanitation": "Sanitation complaints rising",
        "water_supply": "Water supply disruption detected",
        "healthcare": "Healthcare access issues identified",
        "roads_transport": "Transport infrastructure concerns",
        "power": "Power supply interruption",
        "public_safety": "Public safety risk identified"
    }
    
    if category in category_explanations:
        explanation.append(category_explanations[category])
    
    # Location-based
    if location.get("ward"):
        explanation.append(f"High concentration in {location['ward']}")
    
    # Historical correlations
    if historical:
        for hist in historical:
            if hist.get("type") == "ward_history":
                explanation.append(f"Historical pattern in {location.get('ward', 'area')}")
            elif "dengue" in hist.get("description", "").lower():
                explanation.append("Historical dengue correlation detected")
            elif "hospital" in hist.get("description", "").lower():
                explanation.append("Hospital proximity detected")
    
    # Risk level
    if simulation["risk_increase"] in ["high", "critical"]:
        explanation.append(f"Escalating risk ({simulation['risk_increase']} level)")
    
    # Population impact
    if simulation["affected_population"] > 1000:
        explanation.append(f"Large population at risk ({simulation['affected_population']} people)")
    
    return explanation if explanation else ["Impact assessment in progress"]


def _get_mitigation_suggestions(
    category: str,
    risk_level: str
) -> List[str]:
    """Get mitigation suggestions based on category and risk"""
    suggestions = []
    
    category_suggestions = {
        "sanitation": [
            "Deploy sanitation teams immediately",
            "Increase waste collection frequency",
            "Monitor for disease outbreaks"
        ],
        "water_supply": [
            "Deploy water tankers to affected areas",
            "Check pipeline infrastructure",
            "Set up temporary water distribution points"
        ],
        "healthcare": [
            "Mobilize healthcare teams",
            "Check hospital capacity",
            "Ensure ambulance availability"
        ],
        "roads_transport": [
            "Deploy repair teams",
            "Set up traffic diversions",
            "Prioritize critical routes"
        ],
        "power": [
            "Deploy repair crews",
            "Set up backup power sources",
            "Prioritize critical facilities"
        ]
    }
    
    if category in category_suggestions:
        suggestions.extend(category_suggestions[category][:2])  # Top 2 suggestions
    
    if risk_level in ["high", "critical"]:
        suggestions.append("Consider emergency response protocols")
        suggestions.append("Notify senior officials")
    
    return suggestions if suggestions else ["Monitor situation closely"]


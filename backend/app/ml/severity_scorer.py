"""
Severity & Human Harm Scoring Model
"""
from typing import Dict, Any, List, Optional
import math


class SeverityScorer:
    """Severity and human harm scoring model"""
    
    # Health risk keywords
    HEALTH_RISK_KEYWORDS = [
        "disease", "outbreak", "epidemic", "contamination", "poison",
        "hospital", "emergency", "critical", "death", "fatal",
        "mosquito", "dengue", "malaria", "cholera", "diarrhea"
    ]
    
    # Life-threatening indicators
    LIFE_THREAT_KEYWORDS = [
        "death", "fatal", "critical", "emergency", "accident",
        "fire", "collapse", "explosion", "poisoning"
    ]
    
    def __init__(self):
        """Initialize severity scorer"""
        # In production, load trained model from Azure ML
        pass
    
    async def score(
        self,
        complaint_text: str,
        service_category: str,
        location_ward: Optional[str] = None,
        location_city: Optional[str] = None,
        duration_unresolved_hours: float = 0.0,
        complaint_count: int = 1,
        vulnerable_population: bool = False,
        proximity_to_hospital: Optional[float] = None,
        proximity_to_school: Optional[float] = None,
        health_risk_keywords: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Calculate severity and human harm scores"""
        text_lower = complaint_text.lower()
        
        # Base severity components
        health_risk_score = self._calculate_health_risk(text_lower, health_risk_keywords)
        life_threat_score = self._calculate_life_threat(text_lower)
        duration_score = self._calculate_duration_score(duration_unresolved_hours)
        scale_score = self._calculate_scale_score(complaint_count)
        vulnerability_score = 0.5 if vulnerable_population else 0.0
        infrastructure_score = self._calculate_infrastructure_score(
            proximity_to_hospital, proximity_to_school
        )
        
        # Combine scores (weighted) - Adjusted to be more sensitive to critical factors
        severity_score = (
            health_risk_score * 0.3 +
            life_threat_score * 0.3 +  # Increased from 0.25
            duration_score * 0.2 +      # Increased from 0.15
            scale_score * 0.1 +          # Decreased from 0.15
            vulnerability_score * 0.05 + # Decreased from 0.1
            infrastructure_score * 0.05
        )
        
        # Cap at 1.0
        severity_score = min(1.0, severity_score)
        
        # Human harm score (focuses on direct human impact)
        human_harm_score = (
            health_risk_score * 0.4 +
            life_threat_score * 0.4 +
            vulnerability_score * 0.2
        )
        
        # Determine risk level
        if severity_score >= 0.8:
            risk_level = "critical"
        elif severity_score >= 0.6:
            risk_level = "high"
        elif severity_score >= 0.4:
            risk_level = "medium"
        else:
            risk_level = "low"
        
        # Contributing factors
        contributing_factors = {
            "health_risk": health_risk_score,
            "life_threat": life_threat_score,
            "duration_unresolved": duration_unresolved_hours,
            "affected_count": complaint_count,
            "vulnerable_population": vulnerable_population
        }
        
        # Explanation
        explanation = self._generate_explanation(
            severity_score, risk_level, contributing_factors
        )
        
        return {
            "severity_score": round(severity_score, 3),
            "human_harm_score": round(human_harm_score, 3),
            "risk_level": risk_level,
            "contributing_factors": contributing_factors,
            "explanation": explanation
        }
    
    def _calculate_health_risk(self, text: str, keywords: Optional[List[str]]) -> float:
        """Calculate health risk score"""
        if keywords:
            risk_keywords = keywords
        else:
            risk_keywords = self.HEALTH_RISK_KEYWORDS
        
        matches = sum(1 for keyword in risk_keywords if keyword in text)
        # More sensitive: 3+ matches = 1.0, 2 matches = 0.8, 1 match = 0.5
        if matches >= 3:
            return 1.0
        elif matches >= 2:
            return 0.8
        elif matches >= 1:
            return 0.5
        return 0.0
    
    def _calculate_life_threat(self, text: str) -> float:
        """Calculate life-threatening risk score"""
        matches = sum(1 for keyword in self.LIFE_THREAT_KEYWORDS if keyword in text)
        # More sensitive: 2+ matches = 1.0, 1 match = 0.7
        if matches >= 2:
            return 1.0
        elif matches >= 1:
            return 0.7
        return 0.0
    
    def _calculate_duration_score(self, hours: Optional[float]) -> float:
        """Calculate score based on duration"""
        if hours is None or hours == 0:
            return 0.2  # Default for new complaints
        if hours < 24:
            return 0.2
        elif hours < 72:
            return 0.5
        elif hours < 168:  # 1 week
            return 0.8
        else:
            return 1.0
    
    def _calculate_scale_score(self, count: int) -> float:
        """Calculate score based on number of affected people"""
        if count < 10:
            return 0.2
        elif count < 50:
            return 0.5
        elif count < 200:
            return 0.8
        else:
            return 1.0
    
    def _calculate_infrastructure_score(
        self,
        hospital_proximity: Optional[float],
        school_proximity: Optional[float]
    ) -> float:
        """Calculate score based on proximity to critical infrastructure"""
        score = 0.0
        if hospital_proximity and hospital_proximity < 2.0:  # Within 2km
            score += 0.5
        if school_proximity and school_proximity < 1.0:  # Within 1km
            score += 0.5
        return min(1.0, score)
    
    def _generate_explanation(
        self,
        severity: float,
        risk_level: str,
        factors: Dict[str, Any]
    ) -> str:
        """Generate human-readable explanation"""
        parts = [f"Risk level: {risk_level.upper()}"]
        
        if factors["health_risk"] > 0.5:
            parts.append("Health risk indicators detected")
        if factors["life_threat"] > 0.5:
            parts.append("Life-threatening indicators present")
        if factors["duration_unresolved"] > 72:
            parts.append(f"Unresolved for {int(factors['duration_unresolved']/24)} days")
        if factors["affected_count"] > 50:
            parts.append(f"Affecting {factors['affected_count']}+ people")
        if factors["vulnerable_population"]:
            parts.append("Vulnerable population affected")
        
        return ". ".join(parts) + "."


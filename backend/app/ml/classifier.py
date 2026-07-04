"""
Complaint Classification Model
"""
from typing import Dict, Any, List
import re


class ComplaintClassifier:
    """Transformer-based complaint classifier"""
    
    # Service categories
    CATEGORIES = [
        "water_supply",
        "healthcare",
        "sanitation",
        "roads_transport",
        "power",
        "public_safety",
        "education",
        "housing",
        "other"
    ]
    
    # Keyword mappings (in production, this would be a trained model)
    KEYWORD_MAPPINGS = {
        "water_supply": ["water", "supply", "shortage", "pipeline", "tap", "drinking", "borewell"],
        "healthcare": ["hospital", "clinic", "doctor", "medicine", "ambulance", "health", "disease"],
        "sanitation": ["garbage", "waste", "drainage", "sewage", "toilet", "clean", "dirty"],
        "roads_transport": ["road", "pothole", "street", "traffic", "bus", "bridge", "repair"],
        "power": ["electricity", "power", "outage", "voltage", "transformer", "wire"],
        "public_safety": ["crime", "police", "safety", "security", "theft", "accident"],
        "education": ["school", "teacher", "education", "student", "classroom"],
        "housing": ["house", "building", "construction", "slum", "resettlement"]
    }
    
    def __init__(self):
        """Initialize classifier"""
        # In production, load trained model from Azure ML
        pass
    
    async def classify(self, text: str, language: str = "en") -> Dict[str, Any]:
        """Classify complaint text into service category"""
        text_lower = text.lower()
        
        # Score each category
        category_scores = {}
        for category, keywords in self.KEYWORD_MAPPINGS.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            category_scores[category] = score
        
        # Get best match
        if not category_scores or max(category_scores.values()) == 0:
            best_category = "other"
            confidence = 0.3
        else:
            best_category = max(category_scores, key=category_scores.get)
            max_score = category_scores[best_category]
            total_score = sum(category_scores.values())
            confidence = min(0.95, max_score / max(total_score, 1))
        
        # Alternative categories
        alternatives = sorted(
            [(cat, score) for cat, score in category_scores.items() if cat != best_category],
            key=lambda x: x[1],
            reverse=True
        )[:3]
        
        return {
            "service_category": best_category,
            "confidence": confidence,
            "alternative_categories": [
                {"category": cat, "score": score} for cat, score in alternatives
            ]
        }


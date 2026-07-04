"""
AI Metadata API - Exposes explainable AI information (NOT raw models)
"""
from fastapi import APIRouter
from typing import Dict, Any, List

router = APIRouter()


@router.get("/models")
async def get_ai_models() -> Dict[str, Any]:
    """
    Get information about AI models used in the system.
    Returns metadata only - never raw model weights or parameters.
    """
    return {
        "models": [
            {
                "id": "complaint-classifier",
                "name": "Complaint Classification Model",
                "type": "NLP Classification",
                "purpose": "Automatically categorizes complaints into service categories",
                "categories": [
                    "water_supply",
                    "healthcare",
                    "sanitation",
                    "roads_transport",
                    "power",
                    "public_safety",
                    "education",
                    "housing",
                    "other"
                ],
                "supported_languages": ["en", "hi"],  # English + one Indian language
                "deployment_status": "production",
                "version": "1.0.0"
            },
            {
                "id": "severity-scorer",
                "name": "Severity & Human Harm Scoring Model",
                "type": "Rule-Augmented ML",
                "purpose": "Calculates severity and human harm scores based on multiple risk factors",
                "deployment_status": "production",
                "version": "1.0.0"
            },
            {
                "id": "complaint-embeddings",
                "name": "Complaint Embedding Model",
                "type": "Semantic Similarity",
                "purpose": "Generates embeddings for deduplication and clustering",
                "deployment_status": "production",
                "version": "1.0.0"
            },
            {
                "id": "anomaly-detector",
                "name": "Early Warning Pattern Detection",
                "type": "Time-Series Anomaly Detection",
                "purpose": "Detects unusual patterns and escalation risks",
                "deployment_status": "production",
                "version": "1.0.0"
            }
        ],
        "total_models": 4,
        "note": "These are metadata descriptions. Raw model weights and parameters are not exposed for security and intellectual property reasons."
    }


@router.get("/scoring-logic")
async def get_scoring_logic() -> Dict[str, Any]:
    """
    Get explainable scoring logic and factors.
    Shows HOW decisions are made, not the raw algorithms.
    """
    return {
        "severity_scoring": {
            "description": "Severity scores range from 0.0 to 1.0, where higher scores indicate greater urgency and human impact risk.",
            "components": [
                {
                    "factor": "Health Risk Indicators",
                    "weight": 0.3,
                    "description": "Detects keywords related to health threats, disease outbreaks, contamination",
                    "keywords_examples": ["disease", "outbreak", "contamination", "hospital", "mosquito", "dengue"],
                    "contribution": "Higher presence of health risk keywords increases severity"
                },
                {
                    "factor": "Life-Threatening Indicators",
                    "weight": 0.25,
                    "description": "Identifies immediate threats to human life",
                    "keywords_examples": ["death", "fatal", "critical", "emergency", "accident", "fire"],
                    "contribution": "Presence of life-threatening keywords significantly increases severity"
                },
                {
                    "factor": "Duration Unresolved",
                    "weight": 0.15,
                    "description": "Longer unresolved issues pose greater risk",
                    "scoring": {
                        "< 24 hours": 0.2,
                        "24-72 hours": 0.5,
                        "72-168 hours (1 week)": 0.8,
                        "> 1 week": 1.0
                    }
                },
                {
                    "factor": "Scale of Impact",
                    "weight": 0.15,
                    "description": "Number of people affected",
                    "scoring": {
                        "< 10 people": 0.2,
                        "10-50 people": 0.5,
                        "50-200 people": 0.8,
                        "> 200 people": 1.0
                    }
                },
                {
                    "factor": "Vulnerable Population",
                    "weight": 0.1,
                    "description": "Issues affecting elderly, disabled, or low-income communities",
                    "contribution": "Adds 0.1 to severity score if vulnerable population is affected"
                },
                {
                    "factor": "Proximity to Critical Infrastructure",
                    "weight": 0.05,
                    "description": "Issues near hospitals or schools",
                    "contribution": "Within 2km of hospital or 1km of school increases severity"
                }
            ],
            "risk_levels": {
                "critical": {"min": 0.8, "description": "Immediate action required, high risk to human life"},
                "high": {"min": 0.6, "max": 0.8, "description": "Urgent attention needed, significant impact"},
                "medium": {"min": 0.4, "max": 0.6, "description": "Important issue requiring timely response"},
                "low": {"max": 0.4, "description": "Standard priority, routine handling"}
            }
        },
        "human_harm_scoring": {
            "description": "Human harm score focuses specifically on direct impact on people's health and safety",
            "components": [
                {
                    "factor": "Health Risk",
                    "weight": 0.4,
                    "description": "Direct health implications"
                },
                {
                    "factor": "Life Threat",
                    "weight": 0.4,
                    "description": "Immediate danger to life"
                },
                {
                    "factor": "Vulnerable Population",
                    "weight": 0.2,
                    "description": "Impact on at-risk communities"
                }
            ]
        },
        "note": "This scoring logic is transparent and explainable. All factors contributing to a score can be traced and understood."
    }


@router.get("/explainability")
async def get_explainability_info() -> Dict[str, Any]:
    """
    Get information about how AI explanations are generated.
    """
    return {
        "explanation_methods": [
            {
                "method": "Feature Attribution",
                "description": "Shows which factors contributed most to the severity score",
                "used_for": "Severity scoring explanations"
            },
            {
                "method": "Rule-Based Templates",
                "description": "Human-readable explanations based on detected patterns",
                "used_for": "Priority ranking explanations"
            },
            {
                "method": "Factor Breakdown",
                "description": "Lists all contributing factors with their weights",
                "used_for": "Transparency in decision-making"
            }
        ],
        "explanation_components": [
            "Key factors that influenced the decision",
            "Urgency reasoning in plain language",
            "Human impact summary",
            "Confidence levels and uncertainty indicators"
        ],
        "what_ai_decides": [
            "Service category classification",
            "Severity and risk level scoring",
            "Incident clustering and deduplication",
            "Escalation probability estimation"
        ],
        "what_ai_does_not_decide": [
            "Final action to be taken (human decision)",
            "Resource allocation (human decision)",
            "Resolution timeline (human decision)",
            "Policy changes (human decision)",
            "Budget allocation (human decision)"
        ],
        "human_oversight": {
            "description": "All AI outputs are recommendations for human review",
            "manual_override": "Officials can override any AI recommendation",
            "transparency": "All AI decisions are logged and explainable",
            "accountability": "Final decisions remain with human officers"
        }
    }


@router.get("/fairness")
async def get_fairness_measures() -> Dict[str, Any]:
    """
    Get information about fairness and bias mitigation measures.
    """
    return {
        "bias_mitigation": [
            {
                "measure": "Bias-Aware Weighting",
                "description": "Prevents digitally vocal areas from overpowering rural or low-income regions",
                "implementation": "Geographic and demographic balancing in scoring"
            },
            {
                "measure": "Voice-Based Support",
                "description": "Supports low-literacy users through voice input",
                "implementation": "Call center transcript processing"
            },
            {
                "measure": "Regional Language Support",
                "description": "Ensures accessibility across language barriers",
                "implementation": "Multilingual complaint processing"
            },
            {
                "measure": "Vulnerable Population Focus",
                "description": "Explicitly tracks and prioritizes issues affecting vulnerable communities",
                "implementation": "Vulnerability indicators in scoring model"
            }
        ],
        "inclusion_features": [
            "Multiple input channels (Twitter, WhatsApp, Portal, Call Center)",
            "Low-literacy friendly interfaces",
            "Regional language support",
            "Offline kiosk support"
        ],
        "monitoring": {
            "description": "Continuous monitoring for bias in AI outputs",
            "metrics": [
                "Geographic distribution of high-priority incidents",
                "Representation of vulnerable populations",
                "Language diversity in processed complaints"
            ]
        }
    }


@router.get("/confidence-ranges")
async def get_confidence_ranges() -> Dict[str, Any]:
    """
    Get information about confidence levels and uncertainty handling.
    """
    return {
        "classification_confidence": {
            "description": "Confidence scores for complaint categorization",
            "ranges": {
                "high": {"min": 0.8, "description": "Very confident in classification"},
                "medium": {"min": 0.5, "max": 0.8, "description": "Moderately confident"},
                "low": {"max": 0.5, "description": "Low confidence, may need human review"}
            }
        },
        "severity_confidence": {
            "description": "Uncertainty indicators in severity scoring",
            "factors_affecting_confidence": [
                "Completeness of complaint information",
                "Historical data availability",
                "Number of similar incidents for comparison"
            ]
        },
        "simulation_confidence": {
            "description": "Confidence decreases over time in impact simulations",
            "example": "24-hour prediction: 90% confidence, 72-hour prediction: 60% confidence"
        },
        "uncertainty_handling": {
            "description": "System explicitly shows uncertainty when confidence is low",
            "implementation": "Confidence bands and uncertainty indicators in all predictions"
        }
    }


@router.get("/input-features")
async def get_input_features() -> Dict[str, Any]:
    """
    Get information about what data the AI models use as input.
    """
    return {
        "classification_features": [
            {
                "feature": "Complaint Text",
                "type": "Text",
                "required": True,
                "description": "The actual complaint description"
            },
            {
                "feature": "Language",
                "type": "String",
                "required": True,
                "description": "Language of the complaint (en, hi, etc.)"
            }
        ],
        "severity_scoring_features": [
            {
                "feature": "Complaint Text",
                "type": "Text",
                "description": "Analyzed for health risk and life-threatening keywords"
            },
            {
                "feature": "Service Category",
                "type": "String",
                "description": "Category from classification model"
            },
            {
                "feature": "Location (Ward/City)",
                "type": "String",
                "description": "Geographic location for infrastructure proximity"
            },
            {
                "feature": "Duration Unresolved",
                "type": "Float (hours)",
                "description": "How long the issue has been unresolved"
            },
            {
                "feature": "Complaint Count",
                "type": "Integer",
                "description": "Number of similar complaints (for clustering)"
            },
            {
                "feature": "Vulnerable Population Flag",
                "type": "Boolean",
                "description": "Whether vulnerable populations are affected"
            },
            {
                "feature": "Proximity to Hospital",
                "type": "Float (km)",
                "description": "Distance to nearest hospital"
            },
            {
                "feature": "Proximity to School",
                "type": "Float (km)",
                "description": "Distance to nearest school"
            }
        ],
        "data_privacy": {
            "description": "No personally identifiable information (PII) is used in AI models",
            "excluded": [
                "Names",
                "Phone numbers",
                "Email addresses",
                "Specific addresses (only ward/city level)"
            ]
        }
    }


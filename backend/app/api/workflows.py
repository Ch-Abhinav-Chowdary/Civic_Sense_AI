"""
Workflow and Stakeholder Management API
Shows institutional workflows, roles, and escalation paths
"""
from fastapi import APIRouter
from typing import Dict, Any, List
from datetime import timedelta

router = APIRouter()


@router.get("/roles")
async def get_workflow_roles() -> Dict[str, Any]:
    """
    Get information about user roles and their responsibilities in the workflow.
    """
    return {
        "roles": [
            {
                "id": "municipal_commissioner",
                "name": "Municipal Commissioner",
                "level": "executive",
                "responsibilities": [
                    "Oversee all critical incidents (severity > 0.8)",
                    "Approve resource allocation for high-priority issues",
                    "Review weekly escalation reports",
                    "Make final decisions on policy-level interventions"
                ],
                "jurisdiction": "Entire municipality",
                "escalation_to": None,
                "typical_response_time": "2-4 hours for critical issues",
                "dashboard_access": ["all_incidents", "critical_only", "escalation_reports", "policy_reviews"]
            },
            {
                "id": "district_collector",
                "name": "District Collector",
                "level": "executive",
                "responsibilities": [
                    "Coordinate multi-ward incidents",
                    "Manage district-level resource allocation",
                    "Oversee cross-departmental issues",
                    "Approve emergency interventions"
                ],
                "jurisdiction": "Entire district",
                "escalation_to": "municipal_commissioner",
                "typical_response_time": "4-6 hours for high-priority issues",
                "dashboard_access": ["district_incidents", "multi_ward_clusters", "resource_allocation"]
            },
            {
                "id": "disaster_management_cell",
                "name": "Disaster Management Cell",
                "level": "operational",
                "responsibilities": [
                    "Respond to life-threatening emergencies",
                    "Coordinate emergency services",
                    "Manage evacuation if needed",
                    "Activate disaster response protocols"
                ],
                "jurisdiction": "Emergency situations only",
                "escalation_to": "municipal_commissioner",
                "typical_response_time": "Immediate (< 1 hour)",
                "dashboard_access": ["critical_incidents", "emergency_alerts", "early_warnings"]
            },
            {
                "id": "health_sanitation_officer",
                "name": "Health & Sanitation Officer",
                "level": "departmental",
                "responsibilities": [
                    "Handle health-related complaints",
                    "Manage sanitation issues",
                    "Coordinate with health department",
                    "Monitor public health risks"
                ],
                "jurisdiction": "Health and sanitation category incidents",
                "escalation_to": "district_collector",
                "typical_response_time": "6-12 hours for high-priority",
                "dashboard_access": ["health_incidents", "sanitation_incidents", "public_health_risks"]
            },
            {
                "id": "water_department_officer",
                "name": "Water Department Officer",
                "level": "departmental",
                "responsibilities": [
                    "Resolve water supply issues",
                    "Coordinate with water board",
                    "Manage water infrastructure",
                    "Handle water quality complaints"
                ],
                "jurisdiction": "Water supply category incidents",
                "escalation_to": "district_collector",
                "typical_response_time": "12-24 hours for standard issues",
                "dashboard_access": ["water_incidents", "infrastructure_alerts"]
            },
            {
                "id": "field_officer",
                "name": "Field Officer",
                "level": "operational",
                "responsibilities": [
                    "On-site assessment and verification",
                    "Initial response and triage",
                    "Coordinate with local teams",
                    "Report back to department officers"
                ],
                "jurisdiction": "Assigned wards",
                "escalation_to": "department_officer",
                "typical_response_time": "2-4 hours for assessment",
                "dashboard_access": ["assigned_incidents", "ward_level_view"]
            }
        ],
        "workflow_stages": [
            {
                "stage": "ingestion",
                "description": "Complaint received from any channel",
                "responsible": "System (automated)",
                "duration": "Real-time"
            },
            {
                "stage": "classification",
                "description": "AI classifies complaint into service category",
                "responsible": "AI System",
                "duration": "< 1 second"
            },
            {
                "stage": "severity_scoring",
                "description": "AI calculates severity and human harm scores",
                "responsible": "AI System",
                "duration": "< 1 second"
            },
            {
                "stage": "clustering",
                "description": "Related complaints grouped into incidents",
                "responsible": "AI System",
                "duration": "< 5 seconds"
            },
            {
                "stage": "assignment",
                "description": "Incident assigned to appropriate officer based on category and severity",
                "responsible": "System (automated routing)",
                "duration": "Real-time"
            },
            {
                "stage": "acknowledgment",
                "description": "Officer acknowledges receipt of incident",
                "responsible": "Assigned Officer",
                "duration": "Within SLA (varies by severity)"
            },
            {
                "stage": "assessment",
                "description": "Field assessment and verification",
                "responsible": "Field Officer",
                "duration": "2-4 hours"
            },
            {
                "stage": "action",
                "description": "Resolution action taken",
                "responsible": "Department Officer",
                "duration": "Varies by issue type"
            },
            {
                "stage": "verification",
                "description": "Resolution verified and closed",
                "responsible": "Department Officer",
                "duration": "Within 24 hours of action"
            }
        ]
    }


@router.get("/escalation")
async def get_escalation_rules() -> Dict[str, Any]:
    """
    Get escalation thresholds, SLA rules, and escalation paths.
    """
    return {
        "escalation_triggers": [
            {
                "trigger": "severity_threshold",
                "description": "Severity score exceeds threshold",
                "thresholds": {
                    "critical": 0.8,
                    "high": 0.6,
                    "medium": 0.4
                },
                "action": "Automatic escalation to next level"
            },
            {
                "trigger": "sla_breach",
                "description": "Response time exceeds SLA",
                "action": "Automatic escalation with notification"
            },
            {
                "trigger": "complaint_volume",
                "description": "Number of related complaints exceeds threshold",
                "threshold": 50,
                "action": "Escalate to district collector"
            },
            {
                "trigger": "vulnerable_population",
                "description": "Issue affects vulnerable population",
                "action": "Priority escalation regardless of severity"
            },
            {
                "trigger": "health_risk_keywords",
                "description": "Health risk indicators detected",
                "action": "Immediate escalation to health department + disaster management"
            },
            {
                "trigger": "manual_escalation",
                "description": "Officer manually escalates issue",
                "action": "Immediate escalation with justification"
            }
        ],
        "sla_rules": [
            {
                "severity_level": "critical",
                "acknowledgment_time": "1 hour",
                "response_time": "4 hours",
                "resolution_time": "24 hours",
                "escalation_if_breached": "Immediate to municipal commissioner"
            },
            {
                "severity_level": "high",
                "acknowledgment_time": "4 hours",
                "response_time": "12 hours",
                "resolution_time": "72 hours",
                "escalation_if_breached": "To district collector"
            },
            {
                "severity_level": "medium",
                "acknowledgment_time": "12 hours",
                "response_time": "48 hours",
                "resolution_time": "7 days",
                "escalation_if_breached": "To department head"
            },
            {
                "severity_level": "low",
                "acknowledgment_time": "24 hours",
                "response_time": "7 days",
                "resolution_time": "30 days",
                "escalation_if_breached": "To department officer"
            }
        ],
        "escalation_paths": [
            {
                "from": "field_officer",
                "to": "department_officer",
                "conditions": [
                    "Issue beyond field officer's authority",
                    "Requires department-level resources",
                    "SLA breach at field level"
                ]
            },
            {
                "from": "department_officer",
                "to": "district_collector",
                "conditions": [
                    "Multi-ward incident",
                    "Cross-departmental coordination needed",
                    "High severity (≥ 0.6) unresolved for 24 hours",
                    "Resource allocation beyond department budget"
                ]
            },
            {
                "from": "district_collector",
                "to": "municipal_commissioner",
                "conditions": [
                    "Critical severity (≥ 0.8)",
                    "District-wide impact",
                    "Policy-level decision required",
                    "Emergency situation"
                ]
            },
            {
                "from": "any_role",
                "to": "disaster_management_cell",
                "conditions": [
                    "Life-threatening situation detected",
                    "Emergency keywords in complaint",
                    "Rapid escalation pattern detected",
                    "Manual emergency flag"
                ]
            }
        ],
        "notification_rules": {
            "critical": {
                "channels": ["SMS", "Email", "Phone Call"],
                "recipients": ["assigned_officer", "department_head", "district_collector", "municipal_commissioner"],
                "frequency": "Immediate + hourly updates until acknowledged"
            },
            "high": {
                "channels": ["SMS", "Email"],
                "recipients": ["assigned_officer", "department_head"],
                "frequency": "Immediate + 4-hourly updates"
            },
            "medium": {
                "channels": ["Email"],
                "recipients": ["assigned_officer"],
                "frequency": "Immediate + daily summary"
            },
            "low": {
                "channels": ["Email"],
                "recipients": ["assigned_officer"],
                "frequency": "Daily batch notification"
            }
        }
    }


@router.get("/handoffs")
async def get_responsibility_handoffs() -> Dict[str, Any]:
    """
    Get information about responsibility handoffs between roles.
    """
    return {
        "handoff_scenarios": [
            {
                "scenario": "Multi-Category Incident",
                "description": "Incident affects multiple service categories",
                "handoff": "Primary officer coordinates with other departments",
                "example": "Water supply issue causing health risk → Water Officer + Health Officer"
            },
            {
                "scenario": "Geographic Escalation",
                "description": "Incident spans multiple wards",
                "handoff": "From ward officer to district collector",
                "example": "Sanitation issue affecting 3 wards → District Collector coordinates"
            },
            {
                "scenario": "Severity Escalation",
                "description": "Severity increases over time",
                "handoff": "Automatic escalation to higher authority",
                "example": "Medium severity → High severity after 48 hours → Escalate to District Collector"
            },
            {
                "scenario": "Emergency Handoff",
                "description": "Life-threatening situation detected",
                "handoff": "Immediate handoff to Disaster Management Cell",
                "example": "Fire, collapse, or mass casualty risk → Disaster Management takes lead"
            },
            {
                "scenario": "Resource Escalation",
                "description": "Issue requires resources beyond department capacity",
                "handoff": "Escalate to district or municipal level",
                "example": "Large infrastructure repair → District Collector approves budget"
            }
        ],
        "handoff_protocols": {
            "notification": "Both parties notified of handoff",
            "documentation": "Handoff reason and context documented",
            "status_update": "Incident status updated to reflect new owner",
            "timeline_preservation": "Original timeline and history maintained",
            "acknowledgment_required": "Receiving party must acknowledge handoff"
        },
        "accountability": {
            "description": "Original assignee remains accountable until handoff acknowledged",
            "tracking": "Full audit trail of all handoffs maintained",
            "review": "Handoff patterns reviewed for process improvement"
        }
    }


@router.get("/metrics")
async def get_workflow_metrics() -> Dict[str, Any]:
    """
    Get workflow performance metrics and KPIs.
    """
    return {
        "sla_compliance": {
            "description": "Percentage of incidents resolved within SLA",
            "target": "≥ 90%",
            "tracked_by": ["severity_level", "department", "officer"]
        },
        "average_response_time": {
            "description": "Average time from incident creation to first response",
            "target": "Critical: < 2 hours, High: < 6 hours",
            "tracked_by": ["severity_level", "category"]
        },
        "escalation_rate": {
            "description": "Percentage of incidents that require escalation",
            "target": "< 15%",
            "tracked_by": ["department", "reason"]
        },
        "handoff_efficiency": {
            "description": "Time taken for responsibility handoffs",
            "target": "< 2 hours",
            "tracked_by": ["handoff_type", "from_role", "to_role"]
        },
        "resolution_rate": {
            "description": "Percentage of incidents successfully resolved",
            "target": "≥ 95%",
            "tracked_by": ["severity_level", "category", "department"]
        }
    }


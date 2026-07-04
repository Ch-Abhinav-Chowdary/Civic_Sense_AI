"""
Seed script to populate database with sample data for testing
"""
import asyncio
from app.core.database import init_db, SessionLocal
from app.models.complaint import Complaint, IncidentCluster
from app.services.complaint_service import ComplaintService
from app.schemas.complaint import ComplaintCreate
from datetime import datetime, timedelta
import random

# Sample complaint data - Designed to create high-priority clusters
SAMPLE_COMPLAINTS = [
    # CLUSTER 1: CRITICAL Water Supply Emergency in Ward 12 (HIGHEST PRIORITY)
    {
        "complaint_text": "CRITICAL EMERGENCY: No water supply in Ward 12 for 6 days. Multiple families affected including elderly residents. Hospital reporting dehydration cases and emergency admissions. Death risk for vulnerable population. Disease outbreak risk. Immediate action required.",
        "service_category": "water_supply",
        "location_ward": "Ward 12",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0760,
        "location_lon": 72.8777,
        "source_channel": "portal",
        "vulnerable_population": True,
        "elderly_density": 0.5,
        "low_income_area": True,
        "proximity_to_hospital": 1.2,  # Very close to hospital
    },
    {
        "complaint_text": "CRITICAL: Water crisis in Ward 12 continues. Over 300 families without water. Health emergency. Contamination detected. Disease outbreak risk. Hospital emergency cases increasing. Critical situation.",
        "service_category": "water_supply",
        "location_ward": "Ward 12",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0761,
        "location_lon": 72.8778,
        "source_channel": "twitter",
        "vulnerable_population": True,
        "elderly_density": 0.5,
        "low_income_area": True,
        "proximity_to_hospital": 1.3,
    },
    {
        "complaint_text": "EMERGENCY: Still no water in Ward 12. Hospital reporting critical dehydration cases. Death risk for elderly. Fatal consequences possible. Critical emergency. Urgent action needed immediately.",
        "service_category": "water_supply",
        "location_ward": "Ward 12",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0762,
        "location_lon": 72.8779,
        "source_channel": "whatsapp",
        "vulnerable_population": True,
        "elderly_density": 0.5,
        "low_income_area": True,
        "proximity_to_hospital": 1.1,  # Very close
    },
    # CLUSTER 2: CRITICAL Sanitation Emergency in Ward 17 (HIGHEST PRIORITY)
    {
        "complaint_text": "CRITICAL EMERGENCY: Garbage not collected for 8 days. Massive mosquito breeding. Dengue outbreak confirmed. Disease epidemic risk. Hospital reporting cases. Death risk. Critical contamination. Immediate evacuation may be needed.",
        "service_category": "sanitation",
        "location_ward": "Ward 17",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0850,
        "location_lon": 72.8800,
        "source_channel": "twitter",
        "vulnerable_population": True,
        "low_income_area": True,
        "proximity_to_hospital": 1.5,  # Close to hospital
        "proximity_to_school": 0.3,  # Very close to school
    },
    {
        "complaint_text": "EMERGENCY: Massive garbage pile-up in Ward 17. Foul smell causing health issues. School children at high risk. Mosquito breeding causing dengue. Disease outbreak. Hospital emergency. Critical situation.",
        "service_category": "sanitation",
        "location_ward": "Ward 17",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0851,
        "location_lon": 72.8801,
        "source_channel": "portal",
        "vulnerable_population": True,
        "low_income_area": True,
        "proximity_to_hospital": 1.6,
        "proximity_to_school": 0.4,
    },
    {
        "complaint_text": "CRITICAL: Sanitation emergency in Ward 17. Garbage blocking all roads. Ambulance cannot access. Dengue epidemic spreading. Disease outbreak. Hospital overwhelmed. Death risk. Critical contamination. Fatal consequences possible.",
        "service_category": "sanitation",
        "location_ward": "Ward 17",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0852,
        "location_lon": 72.8802,
        "source_channel": "call_center",
        "vulnerable_population": True,
        "low_income_area": True,
        "proximity_to_hospital": 1.4,
        "proximity_to_school": 0.5,
    },
    # CLUSTER 3: CRITICAL Road Safety Emergency in Ward 5 (HIGH PRIORITY)
    {
        "complaint_text": "CRITICAL EMERGENCY: Severe potholes causing multiple fatal accidents. Ambulance stuck. Critical hospital route blocked. Emergency vehicles cannot pass. Death occurred. Fatal accident risk. Immediate repair needed.",
        "service_category": "roads_transport",
        "location_ward": "Ward 5",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0700,
        "location_lon": 72.8700,
        "source_channel": "whatsapp",
        "vulnerable_population": False,
        "proximity_to_hospital": 0.5,  # Very close to hospital
    },
    {
        "complaint_text": "EMERGENCY: Road in Ward 5 completely destroyed. Multiple fatal accidents this week. Hospital emergency access completely blocked. Death occurred. Critical situation. Fatal consequences.",
        "service_category": "roads_transport",
        "location_ward": "Ward 5",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0701,
        "location_lon": 72.8701,
        "source_channel": "portal",
        "vulnerable_population": False,
        "proximity_to_hospital": 0.6,
    },
    # CLUSTER 4: CRITICAL Healthcare Emergency in Ward 8 (HIGHEST PRIORITY)
    {
        "complaint_text": "CRITICAL EMERGENCY: No ambulance available in Ward 8. Elderly patient died waiting. Death occurred. Healthcare crisis. Multiple emergency cases. Hospital too far. Fatal consequences. Critical situation.",
        "service_category": "healthcare",
        "location_ward": "Ward 8",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0800,
        "location_lon": 72.8750,
        "source_channel": "call_center",
        "vulnerable_population": True,
        "elderly_density": 0.6,  # High elderly density
        "proximity_to_hospital": 4.0,  # Far from hospital (increases risk)
    },
    {
        "complaint_text": "EMERGENCY: Healthcare crisis in Ward 8. Multiple critical emergency cases. No medical facilities. Death risk high. Hospital access critical. Fatal consequences possible. Elderly at risk.",
        "service_category": "healthcare",
        "location_ward": "Ward 8",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0801,
        "location_lon": 72.8751,
        "source_channel": "portal",
        "vulnerable_population": True,
        "elderly_density": 0.6,
        "proximity_to_hospital": 4.2,
    },
    # CLUSTER 5: CRITICAL Power Outage Emergency in Ward 15 (HIGHEST PRIORITY)
    {
        "complaint_text": "CRITICAL EMERGENCY: Power outage for 5 days in Ward 15. Hospital backup generators failing. Life support systems shutting down. Death risk for patients. Critical emergency. Fatal consequences. Immediate restoration required.",
        "service_category": "power",
        "location_ward": "Ward 15",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0900,
        "location_lon": 72.8850,
        "source_channel": "twitter",
        "vulnerable_population": True,
        "elderly_density": 0.4,
        "proximity_to_hospital": 0.2,  # Very close to hospital
    },
    {
        "complaint_text": "EMERGENCY: Critical power failure in Ward 15. Hospital emergency systems affected. Life support failing. Death risk increasing. Fatal consequences possible. Critical situation.",
        "service_category": "power",
        "location_ward": "Ward 15",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0901,
        "location_lon": 72.8851,
        "source_channel": "whatsapp",
        "vulnerable_population": True,
        "elderly_density": 0.4,
        "proximity_to_hospital": 0.25,
    },
    {
        "complaint_text": "CRITICAL: Power still out in Ward 15. Medical equipment completely failed. Hospital emergency. Life support systems down. Death risk critical. Fatal consequences. Immediate action needed.",
        "service_category": "power",
        "location_ward": "Ward 15",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0902,
        "location_lon": 72.8852,
        "source_channel": "call_center",
        "vulnerable_population": True,
        "elderly_density": 0.4,
        "proximity_to_hospital": 0.22,
    },
    # Additional CRITICAL single complaints (will form clusters due to high severity >= 0.6)
    {
        "complaint_text": "CRITICAL EMERGENCY: Severe flooding in Ward 3. Multiple houses submerged. Death risk. Emergency evacuation needed. Hospital access completely blocked. Fatal consequences possible. Critical situation.",
        "service_category": "public_safety",
        "location_ward": "Ward 3",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0650,
        "location_lon": 72.8650,
        "source_channel": "portal",
        "vulnerable_population": True,
        "low_income_area": True,
        "proximity_to_hospital": 1.8,  # Close to hospital
    },
    {
        "complaint_text": "CRITICAL: Building collapse risk in Ward 20. Cracks widening dangerously. Fatal accident risk. Death risk high. Emergency evacuation needed immediately. School nearby at risk. Critical emergency.",
        "service_category": "housing",
        "location_ward": "Ward 20",
        "location_city": "Mumbai",
        "location_district": "Mumbai",
        "location_lat": 19.0950,
        "location_lon": 72.8900,
        "source_channel": "call_center",
        "vulnerable_population": True,
        "low_income_area": True,
        "proximity_to_school": 0.1,  # Very close to school
    },
]


async def seed_database():
    """Seed the database with sample complaints"""
    print("Initializing database...")
    init_db()
    
    db = SessionLocal()
    try:
        service = ComplaintService(db)
        
        print(f"Creating {len(SAMPLE_COMPLAINTS)} sample complaints...")
        for i, complaint_data in enumerate(SAMPLE_COMPLAINTS, 1):
            # Add some time variation
            hours_ago = random.randint(1, 72)
            reported_at = datetime.now() - timedelta(hours=hours_ago)
            
            # Store duration in raw_data since it's not in ComplaintCreate schema
            complaint_data_copy = complaint_data.copy()
            complaint_data_copy["raw_data"] = {
                "reported_at": reported_at.isoformat(),
                "duration_unresolved_hours": float(hours_ago)
            }
            
            # For high-priority clusters, use longer unresolved times to increase severity
            # Critical categories get 96+ hours (4+ days) to trigger maximum duration score (1.0)
            if complaint_data_copy["service_category"] in ["water_supply", "sanitation", "power", "healthcare", "public_safety", "housing"]:
                hours_ago = random.randint(96, 168)  # 4-7 days (triggers 1.0 duration score for 168+ hours)
                complaint_data_copy["raw_data"]["duration_unresolved_hours"] = float(hours_ago)
                reported_at = datetime.now() - timedelta(hours=hours_ago)
                complaint_data_copy["raw_data"]["reported_at"] = reported_at.isoformat()
            
            complaint_create = ComplaintCreate(**complaint_data_copy)
            complaint = await service.create_complaint(complaint_create)
            
            # Print severity for high-priority items
            severity_info = f" (Severity: {int(complaint.severity_score * 100)}%)" if complaint.severity_score else ""
            print(f"  ✓ Created complaint {i}: {complaint.service_category} in {complaint.location_ward}{severity_info}")
        
        # Generate clusters from complaints
        print("\nGenerating clusters from complaints...")
        print(f"  Total complaints in DB: {db.query(Complaint).count()}")
        print(f"  Unclustered complaints: {db.query(Complaint).filter(Complaint.incident_cluster_id.is_(None)).count()}")
        
        from app.services.cluster_service import ClusterService
        cluster_service = ClusterService(db)
        clusters_created = await cluster_service.create_clusters_from_complaints(min_severity=0.3)
        print(f"\n  ✓ Created {clusters_created} clusters")
        
        print("\n✅ Database seeded successfully!")
        print(f"   Total complaints: {db.query(Complaint).count()}")
        print(f"   Total clusters: {db.query(IncidentCluster).count()}")
        print("\nYou can now:")
        print("  1. Start the backend: python main.py")
        print("  2. Start the frontend: cd ../frontend && npm run dev")
        print("  3. Visit http://localhost:3000 to see the dashboard")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()


if __name__ == "__main__":
    asyncio.run(seed_database())


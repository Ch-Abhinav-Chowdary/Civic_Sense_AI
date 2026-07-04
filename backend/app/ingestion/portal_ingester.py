"""
Government Portal Ingestion Module
"""
from typing import List, Dict, Any
from datetime import datetime
import csv
import io


class PortalIngester:
    """Process government portal complaints (CSV/API)"""
    
    def __init__(self):
        """Initialize portal ingester"""
        pass
    
    async def process_complaints(
        self,
        complaints: List[Dict[str, Any]],
        source_portal: str,
        format: str = "json"
    ) -> List[Dict[str, Any]]:
        """Process portal complaints"""
        if format == "csv":
            return await self._process_csv(complaints, source_portal)
        else:
            return await self._process_json(complaints, source_portal)
    
    async def _process_json(
        self,
        complaints: List[Dict[str, Any]],
        source_portal: str
    ) -> List[Dict[str, Any]]:
        """Process JSON format complaints"""
        processed = []
        
        for complaint in complaints:
            processed_complaint = {
                "complaint_text": complaint.get("description", complaint.get("text", "")),
                "service_category": complaint.get("category", complaint.get("service_category")),
                "location_ward": complaint.get("ward", complaint.get("ward_id")),
                "location_city": complaint.get("city"),
                "location_district": complaint.get("district"),
                "location_lat": complaint.get("latitude", complaint.get("lat")),
                "location_lon": complaint.get("longitude", complaint.get("lon")),
                "source_channel": "portal",
                "source_id": complaint.get("id", complaint.get("complaint_id")),
                "status": complaint.get("status", "pending"),
                "reported_at": self._parse_timestamp(complaint.get("created_at", complaint.get("timestamp"))),
                "raw_data": complaint
            }
            processed.append(processed_complaint)
        
        return processed
    
    async def _process_csv(
        self,
        csv_data: List[str],
        source_portal: str
    ) -> List[Dict[str, Any]]:
        """Process CSV format complaints"""
        # Parse CSV
        reader = csv.DictReader(io.StringIO("\n".join(csv_data)))
        complaints = list(reader)
        
        return await self._process_json(complaints, source_portal)
    
    def _parse_timestamp(self, timestamp: Any) -> datetime:
        """Parse timestamp from various formats"""
        if isinstance(timestamp, datetime):
            return timestamp
        if isinstance(timestamp, str):
            try:
                return datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            except:
                try:
                    return datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
                except:
                    pass
        return datetime.now()


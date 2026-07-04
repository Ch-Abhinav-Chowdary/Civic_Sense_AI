"""
Twitter/X Ingestion Module
"""
from typing import List, Dict, Any, Optional
from datetime import datetime
import re


class TwitterIngester:
    """Process Twitter/X tweets into complaints"""
    
    def __init__(self):
        """Initialize Twitter ingester"""
        # In production, would use Tweepy and Azure Event Grid
        pass
    
    async def process_tweets(
        self,
        tweets: List[Dict[str, Any]],
        keywords: Optional[List[str]] = None,
        geo_bounds: Optional[Dict[str, float]] = None
    ) -> List[Dict[str, Any]]:
        """Process raw tweets into complaint format"""
        complaints = []
        
        for tweet in tweets:
            # Extract text
            text = tweet.get("text", tweet.get("full_text", ""))
            
            # Filter by keywords if provided
            if keywords:
                if not any(kw.lower() in text.lower() for kw in keywords):
                    continue
            
            # Extract location
            location = self._extract_location(tweet)
            
            # Extract timestamp
            timestamp = self._extract_timestamp(tweet)
            
            complaint = {
                "complaint_text": text,
                "source_channel": "twitter",
                "source_id": tweet.get("id_str", tweet.get("id")),
                "location_ward": location.get("ward"),
                "location_city": location.get("city"),
                "location_district": location.get("district"),
                "location_lat": location.get("lat"),
                "location_lon": location.get("lon"),
                "language": tweet.get("lang", "en"),
                "reported_at": timestamp,
                "raw_data": tweet
            }
            
            complaints.append(complaint)
        
        return complaints
    
    def _extract_location(self, tweet: Dict[str, Any]) -> Dict[str, Any]:
        """Extract location from tweet"""
        location = {}
        
        # Try geo coordinates
        if "coordinates" in tweet and tweet["coordinates"]:
            coords = tweet["coordinates"]["coordinates"]
            location["lon"] = coords[0]
            location["lat"] = coords[1]
        
        # Try place
        if "place" in tweet and tweet["place"]:
            place = tweet["place"]
            location["city"] = place.get("name")
            # Try to extract ward/district from place name or full_name
            full_name = place.get("full_name", "")
            if "," in full_name:
                parts = full_name.split(",")
                location["ward"] = parts[0].strip()
                location["district"] = parts[-1].strip() if len(parts) > 1 else None
        
        # Try user location (less reliable)
        if not location.get("city") and "user" in tweet:
            user_location = tweet["user"].get("location", "")
            if user_location:
                location["city"] = user_location
        
        return location
    
    def _extract_timestamp(self, tweet: Dict[str, Any]) -> datetime:
        """Extract timestamp from tweet"""
        created_at = tweet.get("created_at")
        if isinstance(created_at, str):
            # Parse Twitter date format
            try:
                from dateutil import parser
                return parser.parse(created_at)
            except ImportError:
                # Fallback if dateutil not available
                try:
                    return datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                except:
                    pass
            except Exception:
                # If parsing fails, use current time
                pass
        return datetime.now()


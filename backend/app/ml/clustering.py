"""
Complaint Clustering and Deduplication
"""
from typing import List, Dict, Any, Optional
from app.models.complaint import Complaint
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ComplaintClustering:
    """Semantic similarity and clustering engine"""
    
    def __init__(self):
        """Initialize clustering"""
        self.vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
        self.similarity_threshold = 0.7
        self.geo_threshold_km = 0.5  # ~500m
    
    async def cluster(self, complaints: List[Complaint]) -> Dict[str, Any]:
        """Cluster related complaints"""
        if len(complaints) < 2:
            return {"clusters": [], "message": "Need at least 2 complaints"}
        
        # Extract text and locations
        texts = [c.complaint_text for c in complaints]
        locations = [(c.location_lat, c.location_lon) for c in complaints]
        
        # Calculate text similarity
        try:
            vectors = self.vectorizer.fit_transform(texts)
            similarity_matrix = cosine_similarity(vectors)
        except:
            # Fallback if vectorization fails
            similarity_matrix = np.eye(len(complaints))
        
        # Cluster based on similarity and location
        clusters = []
        assigned = set()
        
        for i, complaint in enumerate(complaints):
            if i in assigned:
                continue
            
            cluster = [complaint]
            assigned.add(i)
            
            for j, other in enumerate(complaints):
                if j in assigned or i == j:
                    continue
                
                # Check similarity
                text_sim = similarity_matrix[i][j]
                geo_sim = self._geo_similarity(
                    locations[i], locations[j]
                )
                
                if text_sim >= self.similarity_threshold and geo_sim:
                    cluster.append(other)
                    assigned.add(j)
            
            if len(cluster) > 1:
                clusters.append(cluster)
        
        return {
            "clusters": [
                {
                    "complaint_ids": [c.id for c in cluster],
                    "size": len(cluster)
                }
                for cluster in clusters
            ],
            "total_clustered": sum(len(c) for c in clusters)
        }
    
    async def find_most_similar(
        self,
        complaint: Complaint,
        candidates: List[Complaint]
    ) -> Optional[Complaint]:
        """Find most similar complaint from candidates"""
        if not candidates:
            return None
        
        texts = [complaint.complaint_text] + [c.complaint_text for c in candidates]
        
        try:
            vectors = self.vectorizer.fit_transform(texts)
            similarities = cosine_similarity(vectors[0:1], vectors[1:])[0]
            best_idx = np.argmax(similarities)
            
            if similarities[best_idx] >= self.similarity_threshold:
                # Also check geo proximity
                if self._geo_similarity(
                    (complaint.location_lat, complaint.location_lon),
                    (candidates[best_idx].location_lat, candidates[best_idx].location_lon)
                ):
                    return candidates[best_idx]
        except:
            pass
        
        return None
    
    def _geo_similarity(
        self,
        loc1: tuple,
        loc2: tuple
    ) -> bool:
        """Check if two locations are within threshold"""
        if not loc1[0] or not loc1[1] or not loc2[0] or not loc2[1]:
            return False
        
        # Haversine distance (simplified)
        lat_diff = abs(loc1[0] - loc2[0])
        lon_diff = abs(loc1[1] - loc2[1])
        
        # Rough conversion (1 degree ≈ 111 km)
        distance_km = ((lat_diff ** 2 + lon_diff ** 2) ** 0.5) * 111
        
        return distance_km <= self.geo_threshold_km


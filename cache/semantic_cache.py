import random
from typing import Optional, List, Dict, Any
from .base import BaseCache

def get_embedding(text: str, dim: int = 128) -> List[float]:
    """Deterministic pure-Python embedding generation based on string hash."""
    seed = abs(hash(text)) % (10**6)
    random.seed(seed)
    # Generate random vector
    vec = [random.gauss(0, 1) for _ in range(dim)]
    # Normalize
    norm = sum(x*x for x in vec) ** 0.5
    return [x / (norm if norm > 0 else 1.0) for x in vec]

def cosine_similarity(a: List[float], b: List[float]) -> float:
    """Fallback Pure-Python dot product calculation."""
    return sum(x * y for x, y in zip(a, b))

class SemanticCache(BaseCache):
    def __init__(self):
        self.cache: List[Dict[str, Any]] = []
        
    def get(self, key: str) -> Optional[str]:
        """
        Check if query (key) embedding matches anything in memory with > 0.9 similarity.
        """
        if not self.cache:
            return None
            
        q_emb = get_embedding(key)
        best_similarity = -1.0
        best_response = None
        
        for entry in self.cache:
             sim = cosine_similarity(q_emb, entry["embedding"])
             if sim > best_similarity:
                  best_similarity = sim
                  best_response = entry["response"]
                  
        if best_similarity > 0.9:
             return best_response
        return None
        
    def set(self, key: str, value: str):
         """
         Store query (key), its embedding, and the response string.
         """
         q_emb = get_embedding(key)
         self.cache.append({
              "query": key,
              "embedding": q_emb,
              "response": value
         })


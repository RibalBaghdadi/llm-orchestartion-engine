from abc import ABC, abstractmethod
from typing import Optional

class BaseCache(ABC):
    """Base interface for response caching."""
    
    @abstractmethod
    def get(self, key: str) -> Optional[str]:
        """Retrieve from cache."""
        pass
        
    @abstractmethod
    def set(self, key: str, value: str):
        """Save to cache."""
        pass

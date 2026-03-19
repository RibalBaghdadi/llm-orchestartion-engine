from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BaseMemory(ABC):
    """Base interface for conversation memory."""
    
    @abstractmethod
    def add_message(self, role: str, content: str):
         """Add message to chat history."""
         pass
        
    @abstractmethod
    def get_history(self) -> List[Dict[str, Any]]:
         """Retrieve chat history."""
         pass

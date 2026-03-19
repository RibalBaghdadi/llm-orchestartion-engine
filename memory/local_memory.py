from typing import List, Dict, Any
from .base import BaseMemory

class LocalMemory(BaseMemory):
    """Simple in-memory chat history."""
    
    def __init__(self):
        self.history = []
        
    def add_message(self, role: str, content: str):
        self.history.append({"role": role, "content": content})
        
    def get_history(self) -> List[Dict[str, Any]]:
        return self.history

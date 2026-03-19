# memory/memory.py
from typing import Dict, Any, List

class Memory:
    """
    In-memory stateful store for past user queries and preferences.
    Uses Python dictionaries and lists. No DB required.
    """
    
    def __init__(self):
        self.state = {
            "queries": [],
            "preferences": {}
        }
        
    def add_query(self, query: str):
        """Store past user query."""
        if query and query.strip():
            self.state["queries"].append(query.strip())
            
    def set_preference(self, key: str, value: Any):
        """Store a simple user preference."""
        self.state["preferences"][key] = value
        
    def get_preferences(self) -> Dict[str, Any]:
        """Retrieve client-side preference dictionary."""
        return self.state["preferences"]
        
    def retrieve_memory(self, query: str) -> str:
        """
        Returns recent history instead of fragile substring matching.
        """
        past_queries = self.state["queries"]
        # Filter logic is removed in favor of loaded conversational buffer streams
        recent = past_queries[-5:] 
        prefs = self.state["preferences"]
        pref_summary = ", ".join([f"{k}={v}" for k, v in prefs.items()])
        
        return f"Recent history matches: {recent} | User Preferences: {pref_summary or 'None'}"

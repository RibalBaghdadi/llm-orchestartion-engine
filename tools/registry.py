from typing import Dict
from .base import BaseTool

class ToolRegistry:
    """Registry to manage and retrieve executable tools."""
    
    def __init__(self):
        self._tools: Dict[str, BaseTool] = {}
        
    def register(self, tool: BaseTool):
        self._tools[tool.name] = tool
        
    def get_tool(self, name: str) -> BaseTool:
        if name not in self._tools:
             raise ValueError(f"Tool '{name}' not found.")
        return self._tools[name]


from abc import ABC, abstractmethod

class BaseTool(ABC):
    """Base Tool class interface for LLM execution."""
    
    @property
    @abstractmethod
    def name(self) -> str: pass
    
    @property
    @abstractmethod
    def description(self) -> str: pass
    
    @abstractmethod
    def execute(self, **kwargs) -> str: pass


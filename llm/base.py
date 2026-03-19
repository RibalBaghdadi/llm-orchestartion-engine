from abc import ABC, abstractmethod

class BaseLLM(ABC):
    """Base interface for Large Language Models."""
    
    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """Generate response from prompt."""
        pass

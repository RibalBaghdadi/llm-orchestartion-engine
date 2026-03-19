from typing import List

class Retriever:
    """
    Returns 5 dummy documents for testing.
    Can match via a simple keyword filter or just return all 5 for RAG.
    """
    
    def __init__(self):
        self._docs = [
            "The capital of France is Paris and it is known for its Eiffel Tower.",
            "Artificial Intelligence is transforming code-generation systems like LLMs.",
            "Python is a clean and flexible programming language used for data science.",
            "RAG (Retrieval-Augmented Generation) helps models use external knowledge sources.",
            "Semantic caches help reduce LLM latency and cost by reusing past responses."
        ]
        
    def retrieve(self, query: str, top_k: int = 5) -> List[str]:
        # Simple substring match
        query_words = set(query.lower().split())
        matched_docs = []
        for doc in self._docs:
             doc_words = set(doc.lower().split())
             if query_words.intersection(doc_words):
                  matched_docs.append(doc)
                  
        if matched_docs:
             return matched_docs[:top_k]
             
        # Fallback to all 5 for test compliance
        return self._docs[:top_k]


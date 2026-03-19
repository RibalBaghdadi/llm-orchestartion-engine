import re
from typing import List

class Reranker:
    """
    Reranker to select the best 2 docs based on simple scoring logic.
    Scores by intersection card overlapping query words.
    """
    
    def rerank(self, query: str, documents: List[str], top_n: int = 2) -> List[str]:
        # Strip punctuation to improve matching (e.g., "python?" -> "python")
        query_clean = re.sub(r'[^\w\s]', '', query.lower())
        query_words = set(query_clean.split())
        scored_docs = []
        
        for doc in documents:
            doc_clean = re.sub(r'[^\w\s]', '', doc.lower())
            doc_words = set(doc_clean.split())
            score = len(query_words.intersection(doc_words))
            scored_docs.append((score, doc))
            
        # Sort by score descending
        scored_docs.sort(key=lambda x: x[0], reverse=True)
        # Return top N
        return [doc for score, doc in scored_docs[:top_n]]

from typing import List, Dict
from app.core.logging import logger

def rerank_results(query: str, results: List[Dict]) -> List[Dict]:
    """
    Dummy reranking logic. 
    In a real enterprise system, a cross-encoder model like Cohere Rerank or BGE Reranker
    would be used here. For this portfolio project, we perform a naive lexical boost 
    and sort by the proxy relevance score.
    """
    logger.info("Reranking retrieved results...")
    
    query_terms = set(query.lower().split())
    
    reranked = []
    for doc in results:
        text = doc["text"].lower()
        
        # Simple term overlap boost
        overlap = len(query_terms.intersection(set(text.split())))
        boost = 0.05 * overlap
        
        doc["relevance_score"] += boost
        reranked.append(doc)
        
    # Sort descending by relevance
    reranked = sorted(reranked, key=lambda x: x["relevance_score"], reverse=True)
    return reranked

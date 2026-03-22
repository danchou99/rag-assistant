from typing import List, Dict
from app.retrieval.vectorstore import vectorstore
from app.retrieval.reranker import rerank_results
from app.core.logging import logger

def retrieve(query: str, top_k: int = 5, apply_reranking: bool = True) -> List[Dict]:
    """Retrieves chunks from the vector store and optionally reranks them."""
    logger.info(f"Retrieving top {top_k} chunks for query: '{query}'")
    raw_results = vectorstore.similarity_search(query, top_k=top_k * 2) # Over-fetch for reranking
    
    if not raw_results:
        return []
        
    if apply_reranking:
        results = rerank_results(query, raw_results)
    else:
        results = raw_results
        
    return results[:top_k]

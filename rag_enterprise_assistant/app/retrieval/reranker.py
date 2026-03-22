from typing import List, Dict
from app.core.config import settings
from app.core.logging import logger

cross_encoder = None
try:
    from sentence_transformers import CrossEncoder
    logger.info(f"Loading CrossEncoder model: {settings.CROSS_ENCODER_MODEL}")
    cross_encoder = CrossEncoder(settings.CROSS_ENCODER_MODEL)
except ImportError:
    logger.warning("sentence_transformers not installed. Falling back to naive reranker.")
except Exception as e:
    logger.error(f"Failed to load CrossEncoder: {e}. Falling back to naive reranker.")

def rerank_results(query: str, results: List[Dict]) -> List[Dict]:
    """
    Reranks results using a CrossEncoder model for improved retrieval accuracy.
    Falls back to a naive lexical term-overlap boost if the model cannot be loaded.
    """
    if not results:
        return []
        
    logger.info("Reranking retrieved results...")
    
    if cross_encoder:
        pairs = [[query, doc["text"]] for doc in results]
        try:
            scores = cross_encoder.predict(pairs)
            for idx, doc in enumerate(results):
                doc["relevance_score"] = float(scores[idx])
                
            # Sort descending by cross-encoder relevance score
            reranked = sorted(results, key=lambda x: x["relevance_score"], reverse=True)
            return reranked
        except Exception as e:
            logger.error(f"Error during cross-encoder prediction: {e}. Falling back.")
            
    # --- Fallback Naive Reranker ---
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

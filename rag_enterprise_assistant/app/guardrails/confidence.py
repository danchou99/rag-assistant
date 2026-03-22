from typing import List, Dict

def calculate_confidence(retrieved_chunks: List[Dict], answer: str) -> float:
    """
    Calculates a heuristic confidence score.
    """
    if not retrieved_chunks:
        return 0.0
        
    max_relevance = max([chunk.get("relevance_score", 0.0) for chunk in retrieved_chunks])
    
    if "could not verify" in answer:
        return 0.1
        
    confidence = min(0.99, max_relevance * 1.2)
    return round(float(confidence), 2)

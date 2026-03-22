from typing import List, Dict

def check_grounding(answer: str, context_chunks: List[Dict]) -> float:
    """
    Very naive lexical grounding check for portfolio purposes.
    Returns a score between 0 and 1 representing overlap of significant words.
    """
    answer_words = set([w.lower() for w in answer.split() if len(w) > 4])
    if not answer_words:
        return 1.0 
        
    context_text = " ".join([c["text"].lower() for c in context_chunks])
    
    overlap = sum(1 for w in answer_words if w in context_text)
    return overlap / len(answer_words)

def is_grounded(answer: str, context_chunks: List[Dict], threshold: float = 0.5) -> bool:
    if "I could not verify" in answer or "I don't know" in answer:
        return True
        
    score = check_grounding(answer, context_chunks)
    return score >= threshold

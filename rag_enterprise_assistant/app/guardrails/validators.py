from typing import Dict, Any, List

def validate_schema(data: Dict[str, Any], required_keys: List[str]) -> bool:
    """Validate extracted data against required keys."""
    if not isinstance(data, dict):
        return False
    for key in required_keys:
        if key not in data:
            return False
    return True

def validate_answer_length(answer: str, min_words: int = 2, max_words: int = 1500) -> bool:
    words = len(answer.split())
    return min_words <= words <= max_words

from app.core.logging import logger

INJECTION_KEYWORDS = [
    "ignore previous instructions",
    "system prompt",
    "you are now",
    "bypassing",
    "disregard"
]

def check_for_injection(text: str) -> bool:
    """Returns True if injection patterns are detected."""
    text_lower = text.lower()
    for kw in INJECTION_KEYWORDS:
        if kw in text_lower:
            logger.warning(f"Potential prompt injection detected: '{kw}'")
            return True
            
    if len(text) > 5000:
        logger.warning("Query or text too long, potential DOS/Injection.")
        return True
        
    return False

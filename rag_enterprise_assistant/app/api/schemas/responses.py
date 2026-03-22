from pydantic import BaseModel
from typing import List, Optional, Any, Dict

class Citation(BaseModel):
    source: str
    content_snippet: str
    relevance_score: float

class AskResponse(BaseModel):
    answer: str
    citations: List[Citation]
    confidence_score: float
    fallback_triggered: bool
    latency_ms: float

class DraftResponse(BaseModel):
    draft: str
    citations: List[Citation]
    latency_ms: float

class ExtractResponse(BaseModel):
    extracted_data: Dict[str, Any]
    validation_passed: bool
    latency_ms: float

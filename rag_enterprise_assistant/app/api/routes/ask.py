from fastapi import APIRouter, Depends, HTTPException, status
from app.api.schemas.requests import AskRequest
from app.api.schemas.responses import AskResponse
from app.core.security import verify_api_key
from app.guardrails.injection_filter import check_for_injection
from app.generation.qa import generate_answer
from app.analytics.tracker import log_interaction

router = APIRouter()

@router.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest, api_key: str = Depends(verify_api_key)):
    if check_for_injection(request.query):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Query blocked by security filter."
        )
        
    response = generate_answer(query=request.query, require_citations=request.require_citations)
    
    coverage_ratio = 1.0 if response.citations else 0.0
    
    log_interaction(
        query_text=request.query,
        latency_ms=response.latency_ms,
        chunks_retrieved=len(response.citations),
        citation_count=len(response.citations),
        citation_coverage_ratio=coverage_ratio,
        confidence_score=response.confidence_score,
        fallback_triggered=response.fallback_triggered,
        query_intent="ask",
        user_id=request.user_id
    )
    
    return response

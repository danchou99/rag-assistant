from fastapi import APIRouter, Depends, HTTPException, status
from app.api.schemas.requests import DraftRequest
from app.api.schemas.responses import DraftResponse
from app.core.security import verify_api_key
from app.guardrails.injection_filter import check_for_injection
from app.generation.drafting import generate_draft
from app.analytics.tracker import log_interaction

router = APIRouter()

@router.post("/draft", response_model=DraftResponse)
def create_draft(request: DraftRequest, api_key: str = Depends(verify_api_key)):
    if check_for_injection(request.topic):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Topic blocked by security filter."
        )
        
    response = generate_draft(topic=request.topic, document_types=request.document_types)
    
    log_interaction(
        query_text=request.topic,
        latency_ms=response.latency_ms,
        chunks_retrieved=len(response.citations),
        citation_count=len(response.citations),
        citation_coverage_ratio=1.0 if response.citations else 0.0,
        confidence_score=0.9,
        fallback_triggered=False,
        query_intent="draft",
        user_id=request.user_id
    )
    
    return response

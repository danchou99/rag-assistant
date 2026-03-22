from fastapi import APIRouter, Depends, HTTPException, status
from app.api.schemas.requests import ExtractRequest
from app.api.schemas.responses import ExtractResponse
from app.core.security import verify_api_key
from app.guardrails.injection_filter import check_for_injection
from app.generation.structured_extraction import extract_structured_data
from app.analytics.tracker import log_interaction

router = APIRouter()

@router.post("/extract", response_model=ExtractResponse)
def extract_data(request: ExtractRequest, api_key: str = Depends(verify_api_key)):
    if check_for_injection(request.text):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Text blocked by security filter."
        )
        
    response = extract_structured_data(text=request.text)
    
    log_interaction(
        query_text=request.text[:200], 
        latency_ms=response.latency_ms,
        chunks_retrieved=0,
        citation_count=0,
        citation_coverage_ratio=1.0 if response.validation_passed else 0.0,
        confidence_score=1.0 if response.validation_passed else 0.0,
        fallback_triggered=not response.validation_passed,
        query_intent="extract",
        user_id=request.user_id
    )
    
    return response

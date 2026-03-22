from fastapi import APIRouter, Depends
from app.core.security import verify_api_key
from app.analytics.metrics import get_summary_metrics

router = APIRouter()

@router.get("/summary")
def get_analytics_summary(api_key: str = Depends(verify_api_key)):
    return get_summary_metrics()

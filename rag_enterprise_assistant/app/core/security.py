from fastapi import Security, HTTPException, status
from fastapi.security import APIKeyHeader

API_KEY_HEADER = APIKeyHeader(name="X-API-Key", auto_error=False)

def verify_api_key(api_key: str = Security(API_KEY_HEADER)):
    """
    Dummy API key verification for portfolio demonstration.
    In a real app, this would validate against a DB or standard secret.
    """
    # if api_key != "your-secret-key":
    #     raise HTTPException(
    #         status_code=status.HTTP_403_FORBIDDEN,
    #         detail="Could not validate credentials"
    #     )
    return api_key

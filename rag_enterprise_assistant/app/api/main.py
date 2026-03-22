from fastapi import FastAPI
from app.core.config import settings
from app.api.routes import ask, draft, extract, analytics

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Enterprise RAG Assistant API for Ask, Draft, Extract and Analytics.",
    version="1.0.0"
)

app.include_router(ask.router, prefix="/api/v1", tags=["Ask"])
app.include_router(draft.router, prefix="/api/v1", tags=["Draft"])
app.include_router(extract.router, prefix="/api/v1", tags=["Extract"])
app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["Analytics"])

@app.get("/")
def health_check():
    return {"status": "ok", "project": settings.PROJECT_NAME}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=settings.API_PORT)

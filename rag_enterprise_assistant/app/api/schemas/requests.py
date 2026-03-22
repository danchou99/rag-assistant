from pydantic import BaseModel, Field
from typing import Optional, List

class AskRequest(BaseModel):
    query: str = Field(..., description="The user's question or prompt.")
    require_citations: bool = Field(True, description="Strictly require citations.")
    user_id: Optional[str] = Field("anonymous", description="User ID for analytics tracking.")

class DraftRequest(BaseModel):
    topic: str = Field(..., description="Topic or prompt for the draft.")
    document_types: List[str] = Field(default_factory=lambda: ["manual", "ticket", "log"])
    user_id: Optional[str] = Field("anonymous", description="User ID for analytics tracking.")

class ExtractRequest(BaseModel):
    text: str = Field(..., description="Unstructured text to extract data from.")
    user_id: Optional[str] = Field("anonymous", description="User ID for analytics tracking.")

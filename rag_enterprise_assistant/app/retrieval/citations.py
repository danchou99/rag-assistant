from typing import List, Dict
from app.api.schemas.responses import Citation

def format_citations(retrieved_chunks: List[Dict]) -> List[Citation]:
    """Converts raw retrieved dictionaries into Pydantic Citation objects."""
    citations = []
    for chunk in retrieved_chunks:
        source_name = chunk["metadata"].get("source", "Unknown")
        snippet = chunk["text"][:150] + "..." if len(chunk["text"]) > 150 else chunk["text"]
        
        citations.append(
            Citation(
                source=source_name,
                content_snippet=snippet,
                relevance_score=chunk.get("relevance_score", 0.0)
            )
        )
    return citations

def build_context_string(retrieved_chunks: List[Dict]) -> str:
    """Builds a formatted string of context for the LLM prompt."""
    context_parts = []
    for i, chunk in enumerate(retrieved_chunks, 1):
        source = chunk["metadata"].get("source", "Unknown")
        text = chunk["text"]
        context_parts.append(f"--- Document [{i}] (Source: {source}) ---\\n{text}")
    return "\\n\\n".join(context_parts)

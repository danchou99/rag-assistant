import time
from typing import Tuple
from openai import OpenAI
from app.core.config import settings
from app.retrieval.retriever import retrieve
from app.retrieval.citations import format_citations, build_context_string
from app.generation.prompts import SYSTEM_QA_PROMPT
from app.api.schemas.responses import AskResponse

client = OpenAI(api_key=settings.OPENAI_API_KEY) if settings.OPENAI_API_KEY and settings.OPENAI_API_KEY != "sk-your-fake-key-here" else None

def generate_answer(query: str, require_citations: bool = True) -> AskResponse:
    start_time = time.time()
    
    # 1. Retrieve
    chunks = retrieve(query, top_k=3, apply_reranking=True)
    citations = format_citations(chunks)
    
    fallback_triggered = False
    confidence_score = 0.0
    answer = ""
    
    # Check minimum retrieval threshold
    if not chunks or (chunks[0].get("relevance_score", 0) < settings.MINIMUM_RETRIEVAL_THRESHOLD and require_citations):
        fallback_triggered = True
        answer = "I could not verify this from the indexed sources due to lack of relevant documents."
        latency = (time.time() - start_time) * 1000
        return AskResponse(
            answer=answer, citations=citations, confidence_score=0.0,
            fallback_triggered=fallback_triggered, latency_ms=latency
        )
        
    context_str = build_context_string(chunks)
    
    if client:
        try:
            response = client.chat.completions.create(
                model=settings.LLM_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_QA_PROMPT.format(context=context_str)},
                    {"role": "user", "content": query}
                ],
                temperature=0.0
            )
            answer = response.choices[0].message.content
            confidence_score = chunks[0].get("relevance_score", 0.8) 
        except Exception as e:
            answer = f"Error generating answer: {e}"
            fallback_triggered = True
    else:
        answer = "This is a mocked answer for the portfolio. Context retrieved:\\n" + context_str[:100] + "..."
        confidence_score = 0.9
        
    # Guardrail: string matching fallback
    if "I could not verify" in answer:
        fallback_triggered = True
        confidence_score = 0.1
        
    latency = (time.time() - start_time) * 1000
    return AskResponse(
        answer=answer, citations=citations, confidence_score=confidence_score,
        fallback_triggered=fallback_triggered, latency_ms=latency
    )

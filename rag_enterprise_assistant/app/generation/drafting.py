import time
from openai import OpenAI
from app.core.config import settings
from app.retrieval.retriever import retrieve
from app.retrieval.citations import format_citations, build_context_string
from app.generation.prompts import SYSTEM_DRAFT_PROMPT
from app.api.schemas.responses import DraftResponse

client = OpenAI(api_key=settings.OPENAI_API_KEY) if settings.OPENAI_API_KEY and settings.OPENAI_API_KEY != "sk-your-fake-key-here" else None

def generate_draft(topic: str, document_types: list[str]) -> DraftResponse:
    start_time = time.time()
    
    chunks = retrieve(topic, top_k=5, apply_reranking=True)
    citations = format_citations(chunks)
    
    context_str = build_context_string(chunks)
    draft = ""
    
    if client:
        try:
            response = client.chat.completions.create(
                model=settings.LLM_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_DRAFT_PROMPT.format(context=context_str, topic=topic)},
                    {"role": "user", "content": "Please generate the draft report now."}
                ],
                temperature=0.4
            )
            draft = response.choices[0].message.content
        except Exception as e:
            draft = f"Error generating draft: {e}"
    else:
        draft = "This is a mocked draft for the portfolio based on: " + topic
        
    latency = (time.time() - start_time) * 1000
    return DraftResponse(
        draft=draft, citations=citations, latency_ms=latency
    )

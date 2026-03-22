import time
import json
from openai import OpenAI
from typing import Dict, Any
from app.core.config import settings
from app.generation.prompts import SYSTEM_EXTRACT_PROMPT
from app.api.schemas.responses import ExtractResponse

client = OpenAI(api_key=settings.OPENAI_API_KEY) if settings.OPENAI_API_KEY and settings.OPENAI_API_KEY != "sk-your-fake-key-here" else None

JSON_SCHEMA = {
    "type": "object",
    "properties": {
        "task_type": {"type": "string"},
        "time_range": {"type": "string"},
        "system": {"type": "string"},
        "issue_category": {"type": "string"},
        "severity": {"type": "string"},
        "requested_output": {"type": "string"}
    },
    "required": ["task_type", "issue_category", "severity"]
}

def extract_structured_data(text: str) -> ExtractResponse:
    start_time = time.time()
    
    extracted = {}
    validation_passed = False
    
    if client:
        try:
            response = client.chat.completions.create(
                model=settings.LLM_MODEL,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": SYSTEM_EXTRACT_PROMPT.format(text=text)},
                    {"role": "user", "content": f"Extract the data. Use this JSON schema:\\n{json.dumps(JSON_SCHEMA)}"}
                ],
                temperature=0.0
            )
            
            content = response.choices[0].message.content
            extracted = json.loads(content)
            validation_passed = True
            
            if not all(k in extracted for k in JSON_SCHEMA["required"]):
                validation_passed = False
                
        except Exception as e:
            extracted = {"error": str(e)}
            validation_passed = False
    else:
        extracted = {
            "task_type": "Summarization",
            "time_range": "yesterday",
            "system": "AuthService",
            "issue_category": "Login failures",
            "severity": "High",
            "requested_output": "Summary report"
        }
        validation_passed = True
        
    latency = (time.time() - start_time) * 1000
    return ExtractResponse(
        extracted_data=extracted, validation_passed=validation_passed, latency_ms=latency
    )

import os
from openai import OpenAI
from app.core.config import settings

# Standardize embedding client
client = None
if settings.OPENAI_API_KEY and settings.OPENAI_API_KEY != "sk-your-fake-key-here":
    client = OpenAI(api_key=settings.OPENAI_API_KEY)

class EmbeddingsAbstration:
    def __init__(self, model_name: str = settings.EMBEDDING_MODEL):
        self.model_name = model_name
        self.client = client

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not self.client:
            # Fallback for portfolio testing: return dummy 1536-d embeddings
            return [[0.1] * 1536 for _ in texts]
            
        response = self.client.embeddings.create(input=texts, model=self.model_name)
        return [data.embedding for data in response.data]

    def embed_query(self, text: str) -> list[float]:
        if not self.client:
            return [0.1] * 1536
        response = self.client.embeddings.create(input=text, model=self.model_name)
        return response.data[0].embedding
        
embedder = EmbeddingsAbstration()

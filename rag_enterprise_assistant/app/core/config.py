from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "RAG Enterprise Assistant"
    API_PORT: int = 8000
    ENVIRONMENT: str = "development"
    
    OPENAI_API_KEY: str = ""
    LLM_MODEL: str = "gpt-4o-mini"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    CROSS_ENCODER_MODEL: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"
    
    CHROMA_DB_DIR: str = "./data/chroma_db"
    SQLITE_DB_PATH: str = "./data/analytics.db"
    
    MINIMUM_RETRIEVAL_THRESHOLD: float = 0.3
    REQUIRE_CITATIONS: bool = True
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()

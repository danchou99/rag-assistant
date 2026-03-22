import sqlite3
import os
from contextlib import contextmanager
from app.core.config import settings
from app.core.logging import logger

def init_db():
    try:
        os.makedirs(os.path.dirname(settings.SQLITE_DB_PATH), exist_ok=True)
        with sqlite3.connect(settings.SQLITE_DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS queries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT,
                    query_text TEXT,
                    query_intent TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    latency_ms REAL,
                    chunks_retrieved INTEGER,
                    citation_count INTEGER,
                    citation_coverage_ratio REAL,
                    confidence_score REAL,
                    fallback_triggered BOOLEAN,
                    user_rating INTEGER DEFAULT 0
                )
            """)
            conn.commit()
    except Exception as e:
        logger.error(f"Failed to initialize analytics DB: {e}")

@contextmanager
def get_db_connection():
    conn = sqlite3.connect(settings.SQLITE_DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def log_interaction(
    query_text: str,
    latency_ms: float,
    chunks_retrieved: int = 0,
    citation_count: int = 0,
    citation_coverage_ratio: float = 0.0,
    confidence_score: float = 0.0,
    fallback_triggered: bool = False,
    query_intent: str = "qa",
    user_id: str = "anonymous"
):
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO queries (
                    user_id, query_text, query_intent, latency_ms, chunks_retrieved,
                    citation_count, citation_coverage_ratio, confidence_score, fallback_triggered
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                user_id, query_text, query_intent, latency_ms, chunks_retrieved,
                citation_count, citation_coverage_ratio, confidence_score, fallback_triggered
            ))
            conn.commit()
    except Exception as e:
        logger.error(f"Failed to log interaction to analytics DB: {e}")

# Call init_db upon importing this module
init_db()

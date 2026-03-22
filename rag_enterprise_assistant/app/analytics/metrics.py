import pandas as pd
from app.analytics.tracker import get_db_connection
from app.core.logging import logger

def get_summary_metrics():
    try:
        with get_db_connection() as conn:
            df = pd.read_sql_query("SELECT * FROM queries", conn)
            
            if df.empty:
                return {
                    "total_queries": 0,
                    "avg_latency_ms": 0.0,
                    "fallback_rate": 0.0,
                    "avg_confidence": 0.0,
                    "avg_citation_coverage": 0.0
                }
                
            return {
                "total_queries": int(len(df)),
                "avg_latency_ms": float(df["latency_ms"].mean()),
                "fallback_rate": float(df["fallback_triggered"].mean()),
                "avg_confidence": float(df["confidence_score"].mean()),
                "avg_citation_coverage": float(df["citation_coverage_ratio"].mean())
            }
    except Exception as e:
        logger.error(f"Failed to compute metrics: {e}")
        return {}

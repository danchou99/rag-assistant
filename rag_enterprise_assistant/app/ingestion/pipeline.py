import os
from app.core.logging import logger
from app.ingestion.loaders import load_documents
from app.ingestion.parsers import parse_documents
from app.ingestion.chunking import chunk_documents
from app.retrieval.vectorstore import vectorstore

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def run_ingestion_pipeline(data_dir: str = None):
    if data_dir is None:
        data_dir = os.path.join(PROJECT_ROOT, "data")
        
    logger.info(f"Starting ingestion pipeline from {data_dir}...")
    
    # 1. Load
    raw_docs = load_documents(data_dir)
    if not raw_docs:
        logger.warning(f"No documents found in {data_dir}.")
        return
    logger.info(f"Loaded {len(raw_docs)} files.")
    
    # 2. Parse
    parsed_docs = parse_documents(raw_docs)
    logger.info(f"Parsed into {len(parsed_docs)} logical sections.")
    
    # 3. Chunk
    chunked_docs = chunk_documents(parsed_docs)
    
    # 4. Index
    vectorstore.add_documents(chunked_docs)
    
    logger.info("Ingestion pipeline completed successfully.")

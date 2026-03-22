import tiktoken
from typing import List, Dict
from app.core.logging import logger

def num_tokens_from_string(string: str, encoding_name: str = "cl100k_base") -> int:
    try:
        encoding = tiktoken.get_encoding(encoding_name)
        num_tokens = len(encoding.encode(string))
        return num_tokens
    except Exception:
        # Fallback approximation
        return len(string.split())

def chunk_text(text: str, chunk_size: int = 250, chunk_overlap: int = 30) -> List[str]:
    """Basic word-based chunker approximating token limits."""
    words = text.split()
    chunks = []
    i = 0
    if not words:
        return []
    while i < len(words):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
        i += max(1, chunk_size - chunk_overlap)
    return chunks

def chunk_documents(parsed_docs: List[Dict], chunk_size: int = 250, chunk_overlap: int = 30) -> List[Dict]:
    chunked_docs = []
    for doc in parsed_docs:
        text = doc["text"]
        metadata = doc["metadata"]
        
        if num_tokens_from_string(text) < chunk_size:
            chunked_docs.append({"text": text, "metadata": metadata})
            continue
            
        chunks = chunk_text(text, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
        for idx, chunk in enumerate(chunks):
            chunk_meta = metadata.copy()
            chunk_meta["chunk_id"] = str(idx)
            chunked_docs.append({"text": chunk, "metadata": chunk_meta})
            
    logger.info(f"Chunked {len(parsed_docs)} docs into {len(chunked_docs)} chunks.")
    return chunked_docs

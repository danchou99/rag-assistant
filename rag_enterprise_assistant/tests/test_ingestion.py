import pytest
from app.ingestion.parsers import parse_manual, parse_log_txt, parse_ticket_csv
from app.ingestion.chunking import chunk_documents

def test_parse_manual():
    content = "# Title\\nSome content"
    docs = parse_manual(content, "path/to/manual.md")
    assert len(docs) == 1
    assert docs[0]["metadata"]["type"] == "manual"
    assert "manual.md" in docs[0]["metadata"]["source"]

def test_chunking():
    docs = [{"text": "word " * 300, "metadata": {"source": "test.txt", "type": "manual"}}]
    chunked = chunk_documents(docs, chunk_size=250, chunk_overlap=30)
    assert len(chunked) > 1
    assert chunked[0]["metadata"]["chunk_id"] == "0"

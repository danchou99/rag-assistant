from app.retrieval.reranker import rerank_results
from app.retrieval.citations import format_citations

def test_reranker():
    query = "database latency"
    results = [
        {"id": "1", "text": "This is about HR policy.", "metadata": {}, "relevance_score": 0.5},
        {"id": "2", "text": "The database has high latency currently.", "metadata": {}, "relevance_score": 0.4}
    ]
    reranked = rerank_results(query, results)
    assert reranked[0]["id"] == "2"

def test_citations():
    chunks = [{"text": "Some text", "metadata": {"source": "doc1.md"}, "relevance_score": 0.9}]
    citations = format_citations(chunks)
    assert len(citations) == 1
    assert citations[0].source == "doc1.md"

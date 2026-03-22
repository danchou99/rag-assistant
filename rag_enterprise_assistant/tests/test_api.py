from fastapi.testclient import TestClient
from app.api.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_ask_endpoint():
    response = client.post("/api/v1/ask", json={"query": "How do I reset my VPN?"})
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert "citations" in data

def test_draft_endpoint():
    response = client.post("/api/v1/draft", json={"topic": "Weekly operations", "document_types": ["manual"]})
    assert response.status_code == 200
    assert "draft" in response.json()

def test_extract_endpoint():
    response = client.post("/api/v1/extract", json={"text": "User cannot login."})
    assert response.status_code == 200
    assert "extracted_data" in response.json()

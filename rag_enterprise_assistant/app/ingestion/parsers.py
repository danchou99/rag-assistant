import csv
from io import StringIO
from typing import List, Dict

def parse_manual(content: str, filepath: str) -> List[Dict]:
    """Parse a markdown manual into sections (simplified approach)"""
    filename = filepath.split("/")[-1] if "/" in filepath else filepath.split("\\")[-1]
    return [{"text": content, "metadata": {"source": filename, "type": "manual"}}]

def parse_ticket_csv(content: str, filepath: str) -> List[Dict]:
    """Parse CSV tickets row by row"""
    filename = filepath.split("/")[-1] if "/" in filepath else filepath.split("\\")[-1]
    reader = csv.DictReader(StringIO(content))
    parsed = []
    for row in reader:
        text = f"Ticket ID: {row.get('ticket_id')}\\nTitle: {row.get('title')}\\nDescription: {row.get('description')}\\nStatus: {row.get('status')}\\nResolution: {row.get('resolution')}"
        parsed.append({
            "text": text,
            "metadata": {
                "source": filename,
                "type": "ticket",
                "ticket_id": row.get("ticket_id")
            }
        })
    return parsed

def parse_log_txt(content: str, filepath: str) -> List[Dict]:
    """Parse log text line by line or block by block"""
    filename = filepath.split("/")[-1] if "/" in filepath else filepath.split("\\")[-1]
    lines = content.strip().split("\\n")
    parsed = []
    # Group every 10 lines as a chunk to keep log context
    for i in range(0, len(lines), 10):
        block = "\\n".join(lines[i:i+10])
        parsed.append({
            "text": block,
            "metadata": {"source": filename, "type": "log"}
        })
    return parsed

def parse_documents(raw_docs: List[Dict]) -> List[Dict]:
    """Routes documents to their specific parsers based on source_type"""
    parsed_documents = []
    for doc in raw_docs:
        if doc["source_type"] == "manual":
            parsed_documents.extend(parse_manual(doc["content"], doc["filepath"]))
        elif doc["source_type"] == "ticket":
            parsed_documents.extend(parse_ticket_csv(doc["content"], doc["filepath"]))
        elif doc["source_type"] == "log":
            parsed_documents.extend(parse_log_txt(doc["content"], doc["filepath"]))
    return parsed_documents

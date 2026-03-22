import os
import glob
from typing import List, Dict

def load_documents(data_dir: str) -> List[Dict]:
    """
    Loads raw files from the data directory.
    Returns a list of dicts: {"filepath": str, "content": str, "source_type": str}
    """
    documents = []
    
    # Load Manuals
    manuals_path = os.path.join(data_dir, "manuals", "*.md")
    for filepath in glob.glob(manuals_path):
        with open(filepath, "r", encoding="utf-8") as f:
            documents.append({
                "filepath": filepath,
                "content": f.read(),
                "source_type": "manual"
            })
            
    # Load Tickets
    tickets_path = os.path.join(data_dir, "tickets", "*.csv")
    for filepath in glob.glob(tickets_path):
        with open(filepath, "r", encoding="utf-8") as f:
            documents.append({
                "filepath": filepath,
                "content": f.read(),
                "source_type": "ticket"
            })
            
    # Load Logs
    logs_path = os.path.join(data_dir, "logs", "*.txt")
    for filepath in glob.glob(logs_path):
        with open(filepath, "r", encoding="utf-8") as f:
            documents.append({
                "filepath": filepath,
                "content": f.read(),
                "source_type": "log"
            })
            
    return documents

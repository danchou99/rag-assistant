import math
import chromadb
from typing import List, Dict
from app.core.config import settings
from app.retrieval.embeddings import embedder
from app.core.logging import logger

class VectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=settings.CHROMA_DB_DIR)
        self.collection_name = "enterprise_knowledge"
        self.collection = self.client.get_or_create_collection(name=self.collection_name)
        
    def add_documents(self, documents: List[Dict]):
        """Accepts a list of dicts with 'text' and 'metadata'"""
        if not documents:
            return
            
        texts = [doc["text"] for doc in documents]
        metadatas = [doc["metadata"] for doc in documents]
        
        # Ensure unique IDs string formatting
        ids = [f"{meta.get('source', 'doc')}_{meta.get('chunk_id', i)}_{meta.get('type', 'unk')}_{i}" for i, meta in enumerate(metadatas)]
        
        logger.info(f"Generating embeddings for {len(texts)} chunks...")
        embeddings = embedder.embed_documents(texts)
        
        logger.info(f"Adding {len(texts)} chunks to ChromaDB at {settings.CHROMA_DB_DIR}...")
        self.collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
        logger.info("Successfully added to vectorstore.")
        
    def similarity_search(self, query: str, top_k: int = 5, filter_dict: dict = None) -> List[Dict]:
        query_embedding = embedder.embed_query(query)
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where=filter_dict
        )
        
        parsed_results = []
        if results['documents'] and results['documents'][0]:
            for i in range(len(results['documents'][0])):
                doc_text = results['documents'][0][i]
                doc_meta = results['metadatas'][0][i]
                doc_id = results['ids'][0][i]
                distance = results['distances'][0][i] if 'distances' in results and results['distances'] else 0.0
                
                # Turn distance into a proxy relevance score. 
                # L2 distance: smaller is better.
                relevance = math.exp(-distance)
                
                parsed_results.append({
                    "id": doc_id,
                    "text": doc_text,
                    "metadata": doc_meta,
                    "relevance_score": relevance
                })
                
        return parsed_results

vectorstore = VectorStore()

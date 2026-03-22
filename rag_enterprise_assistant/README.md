# 🏢 Enterprise RAG Assistant

A production-style Retrieval-Augmented Generation (RAG) assistant over internal manuals, support tickets, and system logs.

## 🚀 Resume-Ready Description
**Enterprise RAG Assistant** is an end-to-end full-stack AI application designed to securely index and query corporate knowledge bases. It features a custom document ingestion pipeline, ChromaDB vector search with lexical reranking, rigorous guardrails against hallucination and prompt injection, and a telemetry system to track API analytics. Built without heavy abstractions like LangChain to demonstrate scalable, maintainable ML engineering practices.

## 🌟 Core Features
- **Multi-Source Ingestion**: Parses Markdown manuals, CSV tickets, and TXT logs into normalized, chunked documents.
- **Grounding & Guardrails**: Enforces citation requirements, filters prompt injection attempts, and provides confidence scoring before returning answers.
- **Structured Extraction**: Converts free-text user queries into structured JSON using rigorous Pydantic schema validation.
- **Report Drafting**: Synthesizes multi-document context to generate comprehensive incident reports.
- **Analytics & Observability**: Logs query latency, citation coverage, and fallback triggers into a local SQLite database for continuous monitoring.

## 📁 Repository Structure
```
rag_enterprise_assistant/
├── app/
│   ├── api/          # FastAPI routes and Pydantic schemas
│   ├── core/         # Configuration, logging, security
│   ├── ingestion/    # Document loaders, parsers, and chunking logic
│   ├── retrieval/    # Embeddings, VectorStore (ChromaDB), and reranking
│   ├── generation/   # QA, Drafting, and Extraction orchestrators
│   ├── guardrails/   # Validators, grounding checks, and injection filters
│   └── analytics/    # Telemetry and metrics trackers
├── data/             # Sample synthetic corporate data & SQLite DB
├── scripts/          # Ingestion and data generation scripts
├── streamlit_app/    # Interactive frontend
├── tests/            # Pytest suites
└── docker-compose.yml # Containerization
```

## 🛠️ Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
2. **Setup Environment**
   Copy `.env.example` to `.env` and configure your settings (e.g., `OPENAI_API_KEY`). *Note: If no key is provided, the API will run in a mocked fallback mode for portfolio demonstration purposes.*
   
3. **Generate Sample Data & Ingest**
   ```bash
   make generate-data
   make ingest
   ```
   
4. **Run the Backend API**
   ```bash
   make run-api
   ```
   
5. **Run the Streamlit UI**
   ```bash
   make run-ui
   ```

## 📐 Key Engineering Decisions
- **Modularity over Frameworks**: Avoided LangChain bindings for the core pipeline to ensure the control flow (Retrieval -> Guardrails -> Generation) remains explicit, debuggable, and extensible.
- **SQLite Analytics**: Selected a lightweight local DB to demonstrate observability tracking (query latency, citation coverage) without requiring an elaborate enterprise metrics stack.
- **Abstracted Embeddings**: The vectorstore indexing logic is decoupled from the embedding provider, allowing easy swaps from OpenAI to local models (e.g., HuggingFace BGE).

## 🔮 Future Improvements Roadmap
- **Advanced Reranking**: Integrate a dedicated cross-encoder (e.g., Cohere) instead of the current lexical overlap naive reranker.
- **Agentic Workflows**: Extend functionality to allow the assistant to trigger actions (e.g., updating ticket status via an API) rather than just read operations.
- **GraphRAG Integration**: Introduce Knowledge Graphs to map connections between historical tickets and manual policies.

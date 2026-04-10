# 📄 Conversational RAG System with LangChain

A professional **conversational Retrieval-Augmented Generation (RAG)** application built with **LangChain**, **FastAPI**, **Streamlit**, **ChromaDB**, and **HuggingFace embeddings**.

This project ingests business or knowledge documents, indexes them into a vector database, and delivers **grounded answers with source citations** through both **single-turn query** and **chat-based API endpoints**, as well as a web interface.

---

## ✨ Key Features

- **Multi-format document ingestion** for `.pdf`, `.docx`, and `.txt` files
- **Chunking and embedding pipeline** for semantic search readiness
- **Chroma vector store** for persistent local retrieval
- **Single-turn RAG queries** via API
- **Conversational chat mode** with lightweight in-memory history
- **Citation-aware responses** with document source tracking
- **FastAPI backend** with interactive Swagger docs
- **Streamlit UI** for simple end-user interaction
- **Modular project structure** suitable for professional development and extension

---

## 🏗️ Architecture Overview

```mermaid
flowchart LR
    A[Documents in data/raw] --> B[Loaders]
    B --> C[Text Splitter]
    C --> D[Embeddings]
    D --> E[Chroma Vector DB]

    F[User Query / Chat Input] --> G[Retriever]
    E --> G
    G --> H[LangChain RAG Chain]
    I[Conversational Memory] --> H
    H --> J[Answer + Citations]
```

### Core Flow

1. Documents are added to `data/raw/`
2. The ingestion pipeline loads and splits them into chunks
3. Chunks are embedded and stored in **ChromaDB**
4. A user submits a question through the API or Streamlit UI
5. Relevant chunks are retrieved and passed to the LLM for grounded answer generation
6. Source metadata is formatted into readable citations

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Backend API | `FastAPI`, `Uvicorn` |
| RAG Framework | `LangChain` |
| Vector Database | `ChromaDB` |
| Embeddings | `HuggingFaceEmbeddings` |
| LLM Support | `Ollama` or `OpenAI` |
| UI | `Streamlit` |
| Logging | `Loguru` |

---

## 📁 Project Structure

```text
app/
├── api/            # FastAPI routes and dependency injection
├── chains/         # RAG and conversational chain logic
├── core/           # Settings and logging
├── ingestion/      # Loaders, splitters, ingestion pipeline
├── llm/            # LLM client and prompt templates
├── models/         # Request/response schemas
├── retrieval/      # Retriever and reranker components
├── services/       # Business logic and citation formatting
└── vectorstore/    # Embedding + vector DB integration

ui/                 # Streamlit frontend
scripts/            # Helper scripts for indexing workflows
tests/              # Test suite
data/               # Raw documents, processed files, persisted vector DB
logs/               # Application logs
```

---

## 🚀 Quick Start

### 1) Clone and set up a virtual environment

```bash
git clone <your-repository-url>
cd P2.2_doc_rag_langchain
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**Git Bash / macOS / Linux**
```bash
source .venv/Scripts/activate
# or: source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

### 2) Configure environment variables

Create or update the `.env` file in the project root:

```env
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
VECTOR_DB_PATH=data/vector_db
COLLECTION_NAME=default
CHUNK_SIZE=500
CHUNK_OVERLAP=100
TOP_K=5
LLM_PROVIDER=ollama
LLM_MODEL=TinyLLama
OPENAI_API_KEY=
```

### Configuration Reference

| Variable | Description |
|---|---|
| `EMBEDDING_MODEL` | HuggingFace embedding model used to vectorize document chunks |
| `VECTOR_DB_PATH` | Local path for the persisted Chroma database |
| `COLLECTION_NAME` | Chroma collection name |
| `CHUNK_SIZE` | Maximum chunk size during splitting |
| `CHUNK_OVERLAP` | Overlap between chunks |
| `TOP_K` | Number of retrieved chunks per query |
| `LLM_PROVIDER` | LLM backend (`ollama` or `openai`) |
| `LLM_MODEL` | Model name for the selected provider |
| `OPENAI_API_KEY` | Required only when `LLM_PROVIDER=openai` |

> If you use `ollama`, ensure the Ollama service is installed and running locally before starting the app.

---

### 3) Add documents for indexing

Place your knowledge-base files inside:

```text
data/raw/
```

Supported formats:

- `.pdf`
- `.docx`
- `.txt`

---

### 4) Run the ingestion pipeline

```bash
python -c "from app.ingestion.pipeline import run_ingestion; run_ingestion('data/raw')"
```

This step will:
- load documents
- split them into chunks
- generate embeddings
- store them in the vector database

---

### 5) Start the API server

```bash
uvicorn app.main:app --reload
```

Once running, open:
- **API Root / Server:** `http://127.0.0.1:8000`
- **Swagger Docs:** `http://127.0.0.1:8000/docs`

---

### 6) Start the Streamlit UI

In a second terminal:

```bash
streamlit run ui/streamlit_app.py
```

The UI supports:
- **Chat (Conversational)** mode
- **Query (Single Turn)** mode
- **Clear Chat** action for resetting session history

---

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/query` | Single-turn RAG query |
| `POST` | `/chat` | Conversational RAG interaction |
| `POST` | `/clear-chat` | Clears in-memory chat history |

### Example: Single Query

```bash
curl -X POST "http://127.0.0.1:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"question":"Summarize the uploaded policy document."}'
```

### Example Response

```json
{
  "answer": "Here is the grounded answer based on the indexed documents.",
  "sources": [
    "policy.pdf (Page 2)",
    "employee_handbook.docx"
  ]
}
```

---

## 🧠 RAG Components

### Ingestion
- `app/ingestion/loaders.py` — loads PDF, TXT, and DOCX files
- `app/ingestion/splitters.py` — splits text into retrievable chunks
- `app/ingestion/pipeline.py` — orchestrates the full indexing workflow

### Retrieval & Generation
- `app/retrieval/retriever.py` — fetches top-k relevant chunks from ChromaDB
- `app/retrieval/reranker.py` — optional cross-encoder reranking support
- `app/chains/rag_langchain.py` — LangChain `RetrievalQA` implementation
- `app/chains/conversational_chain.py` — conversational wrapper with history

### Service Layer
- `app/services/rag_service.py` — main business logic for query and chat flows
- `app/services/citation_service.py` — extracts and formats source citations

---

## ✅ Development Notes

- Logs are written to `logs/app.log`
- The app is configured through `pydantic-settings` and `.env`
- The codebase includes a `tests/` directory for validation and future extension
- The architecture is intentionally modular to support future upgrades such as:
  - better memory management
  - advanced reranking
  - authentication
  - deployment to cloud infrastructure

---

## 📌 Use Cases

This project is a strong foundation for:

- enterprise knowledge assistants
- internal policy and compliance Q&A
- document search portals
- legal or HR document assistants
- research and report-grounded chatbots

---

## 📄 License

Add your preferred license information here if this project is intended for distribution.

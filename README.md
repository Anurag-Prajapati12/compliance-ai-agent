# 🛡️ Compliance AI Agent

An enterprise-grade, multi-agent AI system for automated compliance document analysis using **Retrieval-Augmented Generation (RAG)** and **multi-tenant vector search**.

---

## 🔍 What It Does

Organizations deal with large volumes of compliance documents — policies, regulations, contracts. Manually reviewing them is slow and error-prone. This system automates that process by letting users query compliance documents in natural language and get grounded, accurate answers — with built-in guardrails to prevent hallucinations.

---

## ✨ Key Features

- **Multi-Agent Orchestration** — Specialized agents handle document retrieval, policy analysis, and response generation independently
- **RAG Pipeline** — Hierarchical PDF ingestion with chunking and semantic search for accurate, grounded answers
- **Multi-Tenant Architecture** — Tenant-isolated vector collections in Qdrant; each organization's documents are fully separated
- **Guardrails** — Output validation layer that enforces response boundaries and prevents hallucinated compliance advice
- **Interactive UI** — Streamlit-based interface for uploading documents and querying the agent
- **FastAPI Backend** — RESTful API for document ingestion and query routing
- **Test Suite** — Modular tests covering guardrails, routing, search, ingestion, vector insertion, and full workflow

---

## 🏗️ Architecture

```
User Query
    │
    ▼
FastAPI Router
    │
    ├──► Retrieval Agent ──► Qdrant Vector Search (tenant-isolated)
    │                              │
    ├──► Policy Analysis Agent ◄───┘
    │
    ├──► Response Generation (Gemini / OpenAI)
    │
    └──► Guardrail Layer ──► Final Response
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| LLM | Gemini API (`google-genai`) / OpenAI |
| Agent Framework | LangGraph, LangChain |
| Observability | LangSmith |
| Vector DB | Qdrant (`qdrant-client 1.17`) |
| PDF Processing | PyMuPDF (`fitz`) |
| Backend | FastAPI + Uvicorn |
| Frontend | Streamlit |
| Language | Python 3.10+ |

---

## 📁 Project Structure

```
compliance-ai-agent/
├── app/                    # Core application logic
│   ├── agents/             # Multi-agent definitions
│   ├── ingestion/          # PDF ingestion & chunking pipeline
│   ├── retrieval/          # Vector search & retrieval logic
│   ├── guardrails/         # Output validation & safety layer
│   └── api/                # FastAPI route handlers
├── data/
│   └── tenants/
│       └── merchant_001/   # Sample tenant compliance documents
├── tests/                  # Modular test suite
│   ├── test_guardrail.py
│   ├── test_router.py
│   ├── test_search.py
│   ├── test_ingest.py
│   ├── test_insert_vector.py
│   ├── test_workflow.py
│   ├── test_qdrant.py
│   └── test_llm.py
├── ui.py                   # Streamlit frontend
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Anurag-Prajapati12/compliance-ai-agent.git
cd compliance-ai-agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_gemini_api_key
OPENAI_API_KEY=your_openai_api_key        # optional fallback
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=your_qdrant_api_key        # if using Qdrant Cloud
LANGSMITH_API_KEY=your_langsmith_api_key  # optional, for tracing
LANGCHAIN_TRACING_V2=true
```

### 4. Start Qdrant (via Docker)
```bash
docker run -p 6333:6333 qdrant/qdrant
```

### 5. Run the API
```bash
uvicorn app.main:app --reload
```

### 6. Launch the UI
```bash
streamlit run ui.py
```

---

## 🧪 Running Tests

```bash
# Run all tests
pytest

# Run specific test modules
pytest test_guardrail.py
pytest test_workflow.py
```

---

## 💡 How It Works

1. **Ingest** — Upload compliance PDFs via the UI or API. Documents are parsed, chunked hierarchically, embedded, and stored in a tenant-specific Qdrant collection.
2. **Query** — User submits a natural language compliance question.
3. **Retrieve** — The retrieval agent performs semantic search against the tenant's vector collection and returns the most relevant chunks.
4. **Analyze** — The policy analysis agent reasons over retrieved context.
5. **Generate** — The LLM (Gemini/OpenAI) generates a grounded response using only the retrieved context.
6. **Guardrail** — The output passes through a validation layer to ensure it doesn't hallucinate or go out of scope before being returned to the user.

---

## 🔐 Multi-Tenant Design

Each tenant (organization) gets its own isolated Qdrant collection. This ensures:
- No cross-tenant data leakage
- Secure, per-organization document scoping
- Scalable to multiple clients without code changes

---

## 📌 Future Improvements

- [ ] Add authentication & role-based access control
- [ ] Support for more document types (DOCX, XLSX)
- [ ] Containerize full stack with Docker Compose
- [ ] Add CI/CD pipeline with GitHub Actions

---

## 👨‍💻 Author

**Anurag Prajapati**
[LinkedIn](http://www.linkedin.com/in/anurag-prajapati-228b21292) • [GitHub](https://github.com/Anurag-Prajapati12)
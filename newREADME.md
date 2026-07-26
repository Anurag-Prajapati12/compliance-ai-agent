# 🛡️ Compliance AI Agent

An enterprise-grade **multi-tenant RAG (Retrieval-Augmented Generation) system** that enables organizations to upload compliance documents and query them using natural language — with answers grounded in the actual documents, not model memory.

---

## 🔍 What It Does

Organizations maintain large volumes of compliance documents across multiple merchants:

- Shareholder Registers, Bank Statements, Utility Bills
- Tax Documents, Business Licenses, KYC Documents, Regulatory Forms

Manually searching these is slow and error-prone. This system lets users **upload documents, ask questions in natural language, and receive accurate answers extracted directly from the uploaded files** — with a confidence score for every answer.

---

## ✨ Key Features

- **Multi-Tenant Architecture** — Each merchant's documents are fully isolated in separate Qdrant collections; no cross-merchant data leakage
- **Intelligent Document Router** — Before retrieval, the system determines which document is most relevant to the question (e.g. routes "Who owns the company?" → `shareholder_register.pdf`)
- **Semantic Retrieval** — Finds the most relevant chunks using vector similarity search, not keyword matching
- **Guardrails** — Validates whether retrieved content actually supports the question; returns `INFORMATION_NOT_FOUND` instead of hallucinating
- **LangGraph Workflow** — Modular, node-based orchestration: Router → Retrieval → Guardrail → Answer Generation
- **Structured JSON Responses** — Every answer includes a confidence score combining retrieval similarity and LLM confidence
- **Batch Question Processing** — Upload an Excel or PDF with multiple questions; get all answers back as a downloadable Excel report
- **Streamlit Dashboard** — Select merchant, browse documents, ask questions, or upload batch files
- **FastAPI Backend** — Clean REST API for querying and tenant management

---

## 🏗️ Architecture

```
📥 INGESTION PIPELINE
─────────────────────────────────────────────
PDF Upload (per merchant)
    │
    ▼
PyMuPDF Parser → Text Extraction & Chunking
    │
    ▼
Embedding Model → Semantic Vectors
    │
    ▼
Qdrant (merchant-isolated collection)
    +
Document Index (name, chunks, tenant metadata)


🔍 RETRIEVAL PIPELINE
─────────────────────────────────────────────
User Question
    │
    ▼
LangGraph Workflow
    │
    ├─► [Router Node]       — Selects most relevant document
    │
    ├─► [Retrieval Node]    — Vector search in merchant's Qdrant collection
    │
    ├─► [Guardrail Node]    — Validates retrieved content relevance
    │                         returns INFORMATION_NOT_FOUND if unsupported
    │
    └─► [Answer Node]       — Gemini generates structured JSON response

Output: { "answer": "Anna Schneider owns 60%.", "confidence": 0.91 }
```

---

## 🛠️ Tech Stack

| Layer                  | Technology            |
| ---------------------- | --------------------- |
| Workflow Orchestration | LangGraph             |
| LLM                    | Google Gemini         |
| AI Framework           | LangChain             |
| Vector Database        | Qdrant                |
| PDF Processing         | PyMuPDF (fitz)        |
| Backend                | FastAPI + Uvicorn     |
| Frontend               | Streamlit             |
| Data Processing        | Pandas, NumPy         |
| Excel Export           | XlsxWriter / OpenPyXL |
| Language               | Python 3.10+          |

---

## 📁 Project Structure

```
compliance-ai-agent/
├── app/                        # Core application logic
│   ├── ingestion/              # PDF parsing, chunking, embedding
│   ├── retrieval/              # Vector search & document router
│   ├── workflow/               # LangGraph nodes & pipeline
│   ├── guardrails/             # Relevance validation layer
│   └── api/                   # FastAPI route handlers
├── data/
│   └── tenants/
│       └── merchant_001/       # Sample merchant compliance docs
├── tests/
│   ├── test_guardrail.py
│   ├── test_router.py
│   ├── test_search.py
│   ├── test_ingest.py
│   ├── test_insert_vector.py
│   ├── test_workflow.py
│   ├── test_qdrant.py
│   └── test_llm.py
├── ui.py                       # Streamlit dashboard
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

Create a `.env` file in the root:

```env
GEMINI_API_KEY=your_gemini_api_key
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=your_qdrant_api_key     # if using Qdrant Cloud
LANGSMITH_API_KEY=your_langsmith_key   # optional, for tracing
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

### 6. Launch the Streamlit UI

```bash
streamlit run ui.py
```

---

## 📡 API Reference

### Query a merchant's documents

```http
POST /query
Content-Type: application/json

{
  "tenant_id": "merchant_001",
  "query": "Who owns the company?"
}
```

```json
{
  "answer": "Anna Schneider owns 60%.",
  "confidence": 0.91
}
```

### List available merchants

```http
GET /tenants
```

---

## 🖥️ Streamlit Dashboard

- **Tenant Selection** — Choose which merchant to query
- **Document Browser** — Lists all uploaded documents for the selected merchant
- **Single Question Mode** — Ask a compliance question, get answer + confidence score
- **Batch Mode** — Upload an Excel/PDF with multiple questions → system processes all → download results as Excel report

| Question                    | Answer         | Confidence |
| --------------------------- | -------------- | ---------- |
| Who owns the company?       | Anna Schneider | 0.91       |
| What is the billing period? | January 2026   | 0.88       |

---

## 🗄️ Qdrant Vector Store

Qdrant is the vector database powering all document storage and retrieval in this project.

**How it's used:**

Each merchant gets two dedicated Qdrant collections:

- `merchant_001_docs` — stores embedded document chunks with their text and metadata
- `merchant_001_doc_index` — stores document-level metadata (name, chunk count, tenant ownership) used to power the UI document browser

**What each chunk payload contains:**

```json
{
  "text": "Anna Schneider holds 60% of the company shares...",
  "document_name": "shareholder_register.pdf",
  "chunk_id": 3,
  "tenant_id": "merchant_001"
}
```

**Why Qdrant:**

- Native support for named collections → clean multi-tenant isolation
- Fast approximate nearest neighbour (ANN) search for semantic retrieval
- Rich payload filtering — retrieve chunks scoped to a specific document during router-guided search
- Easy local setup via Docker; cloud-ready via Qdrant Cloud

---

## 🔐 Multi-Merchant Isolation

Each merchant gets completely separate Qdrant collections:

```
merchant_001_docs        merchant_002_docs
merchant_001_doc_index   merchant_002_doc_index
```

No merchant can access another's documents.

---

## ⚠️ Current Limitations

- Gemini free-tier quota can limit batch processing speed
- Batch processing sends one API request per question (sequential, not async)
- No user authentication / authorization yet
- Retrieval returns a limited number of chunks which may miss context for complex questions

---

## 🔮 Future Improvements

- [ ] User authentication (JWT / OAuth)
- [ ] Async batch processing endpoint (`/batch_query`)
- [ ] Response caching
- [ ] Source citations in answers
- [ ] Document upload through the UI
- [ ] Dashboard analytics (queries, confidence trends)
- [ ] Docker Compose for full-stack deployment
- [ ] Audit logging

---

## 👨‍💻 Author

**Anurag Prajapati**
[LinkedIn](http://www.linkedin.com/in/anurag-prajapati-228b21292) • [GitHub](https://github.com/Anurag-Prajapati12)

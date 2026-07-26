# 🛡️ Compliance AI Agent

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit)
![LangGraph](https://img.shields.io/badge/LangGraph-Orchestration-orange?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green?style=for-the-badge)
![Gemini](https://img.shields.io/badge/Google-Gemini-blueviolet?style=for-the-badge)
![Qdrant](https://img.shields.io/badge/Qdrant-Vector_DB-purple?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

</p>

---

# 📖 Overview

Compliance AI Agent is an enterprise-grade **Retrieval-Augmented Generation (RAG)** system that enables organizations to query compliance documents using natural language while ensuring answers remain grounded in retrieved evidence instead of model memory.

Unlike traditional document search systems, the application combines **semantic retrieval**, **workflow orchestration**, and **LLM reasoning** to generate accurate, explainable responses for compliance-related questions.

The system supports **multiple merchants**, where each merchant's documents remain completely isolated inside dedicated Qdrant collections.

---

# 🎯 Problem Statement

Organizations often maintain thousands of compliance documents such as:

- Business Registration Certificates
- Shareholder Registers
- Bank Statements
- Utility Bills
- AML/KYC Documents
- Insurance Policies
- Tax Certificates
- Regulatory Licenses

Searching these documents manually is slow, repetitive, and error-prone.

The Compliance AI Agent automates this process by allowing users to ask questions in natural language while retrieving the most relevant document sections before generating an answer.

---

# 🚀 Key Features

## 🏢 Multi-Tenant Architecture

Each merchant has completely isolated vector collections inside Qdrant, preventing cross-merchant data leakage.

---

## 📄 Intelligent Document Router

Instead of searching every document, the system first predicts which document is most relevant.

Example:

```
Question:
Who owns the company?

↓

Router

↓

shareholder_register.pdf
```

This significantly reduces unnecessary retrieval.

---

## 🔍 Semantic Search

Uses vector similarity search instead of keyword matching.

Benefits:

- understands semantic meaning
- retrieves similar concepts
- works even when keywords differ

---

## 🛡️ Guardrail Validation

Before sending context to Gemini, the system validates whether retrieved chunks actually contain sufficient information.

If not,

```
INFORMATION_NOT_FOUND
```

is returned instead of hallucinating an answer.

---

## 🤖 LangGraph Workflow

The entire RAG pipeline is orchestrated using LangGraph.

Every stage is implemented as an independent node:

- Router
- Retrieval
- Guardrail
- Answer Generation

making the workflow modular and extensible.

---

## 💬 Grounded Answer Generation

Google Gemini generates responses **only from retrieved context**, reducing hallucinations.

Each response includes:

- Answer
- Confidence Score
- Source File
- Retrieval Score
- Response Time

---

## 📊 Benchmark Evaluation

A custom benchmark dataset containing **60 manually verified compliance questions** was created to evaluate the system.

Metrics include:

- Answer Accuracy
- Source Attribution Accuracy
- Hallucination Rate
- Confidence
- Retrieval Score
- Response Time

---

## 📁 Batch Processing

Upload an Excel file containing multiple questions.

The system automatically:

- processes every question
- retrieves relevant documents
- generates answers
- exports the final results into Excel

---

## 🖥 Interactive Dashboard

Built using Streamlit.

Features include:

- Merchant Selection
- Document Browser
- Single Question Mode
- Batch Question Mode
- Downloadable Results

---

# ⚙ Technology Stack

| Layer                  | Technology        |
| ---------------------- | ----------------- |
| Programming Language   | Python            |
| Backend                | FastAPI           |
| Frontend               | Streamlit         |
| Workflow Orchestration | LangGraph         |
| AI Framework           | LangChain         |
| LLM                    | Google Gemini     |
| Vector Database        | Qdrant            |
| Embeddings             | Gemini Embeddings |
| PDF Processing         | PyMuPDF           |
| Data Analysis          | Pandas, NumPy     |
| Testing                | PyTest            |

---

# 📷 Project Screenshots

## Dashboard

> *(Insert your Dashboard screenshot here)*

```md
![Dashboard](Screenshots/dashboard.png)
```

---

## Batch Processing

> *(Insert Batch Processing screenshot here)*

```md
![Batch Processing](Screenshots/batch_processing.png)
```

---

## Evaluation Notebook

> *(Insert Evaluation Notebook screenshot here)*

```md
![Evaluation](Screenshots/evaluation.png)
```

---

## System Architecture

> *(Insert Architecture image here)*

```md
![Architecture](Screenshots/architecture.png)
```

---

# ⭐ Project Highlights

✔ Enterprise-style Multi-Tenant RAG

✔ LangGraph Workflow

✔ Semantic Retrieval using Qdrant

✔ Structured JSON Responses

✔ Confidence Scoring

✔ Source Attribution

✔ Benchmark Evaluation Pipeline

✔ Streamlit Dashboard

✔ FastAPI Backend

✔ Manual Error Analysis

✔ 90% Answer Accuracy

✔ 90% Source Attribution Accuracy

# 🏗️ System Architecture

The Compliance AI Agent follows a modular Retrieval-Augmented Generation (RAG) architecture designed for enterprise compliance document analysis.

The complete pipeline consists of three major stages:

1. Data Ingestion Pipeline
2. Query Processing Pipeline
3. Evaluation Pipeline

Each stage is independent, making the system scalable, maintainable, and easy to extend.

---

# 🏛 High-Level Architecture

```text
                          ┌──────────────────────────┐
                          │        End User          │
                          │ (Streamlit Dashboard)    │
                          └─────────────┬────────────┘
                                        │
                                        ▼
                          ┌──────────────────────────┐
                          │      FastAPI Backend     │
                          │     REST API Layer       │
                          └─────────────┬────────────┘
                                        │
                                        ▼
                          ┌──────────────────────────┐
                          │   LangGraph Workflow     │
                          │ Workflow Orchestration   │
                          └─────────────┬────────────┘
                                        │
          ┌─────────────────────────────┼─────────────────────────────┐
          ▼                             ▼                             ▼
 ┌─────────────────┐          ┌──────────────────┐         ┌──────────────────┐
 │ Document Router │ ───────► │ Qdrant Retrieval │ ───────►│ Guardrail Check  │
 └─────────────────┘          └──────────────────┘         └──────────────────┘
                                                                   │
                                                                   ▼
                                                   ┌──────────────────────────┐
                                                   │ Google Gemini LLM        │
                                                   │ Response Generation      │
                                                   └─────────────┬────────────┘
                                                                 │
                                                                 ▼
                                                 ┌─────────────────────────────┐
                                                 │ Structured JSON Response    │
                                                 │ • Answer                    │
                                                 │ • Confidence                │
                                                 │ • Source File               │
                                                 │ • Retrieval Score           │
                                                 │ • Response Time             │
                                                 └─────────────┬───────────────┘
                                                               │
                                                               ▼
                                                    Streamlit Dashboard
```

---

## Workflow Description

The query processing workflow executes sequentially:

1. User submits a compliance question.
2. FastAPI receives the request.
3. LangGraph orchestrates the complete workflow.
4. Document Router predicts the most relevant document.
5. Qdrant retrieves semantically similar chunks.
6. Guardrails verify retrieved context.
7. Gemini generates a grounded response.
8. API returns structured JSON back to the dashboard.

---

# 📥 Data Ingestion Architecture

Before users can query documents, every compliance document passes through an ingestion pipeline.

```text
                     Compliance Documents (PDF)
                                 │
                                 ▼
                   ┌────────────────────────┐
                   │     PyMuPDF Parser     │
                   │ Extract Document Text  │
                   └────────────┬───────────┘
                                │
                                ▼
                  ┌──────────────────────────┐
                  │ Compliance-aware Chunking│
                  │ Preserve Semantic Blocks │
                  └────────────┬─────────────┘
                               │
                               ▼
                 ┌───────────────────────────┐
                 │ Gemini Embedding Model    │
                 │ Vector Representation     │
                 └────────────┬──────────────┘
                              │
                              ▼
               ┌─────────────────────────────────┐
               │     Qdrant Vector Database       │
               └────────────┬─────────────────────┘
                            │
        ┌───────────────────┼────────────────────┐
        ▼                                        ▼
merchant_001_docs                   merchant_001_doc_index

merchant_002_docs                   merchant_002_doc_index

merchant_003_docs                   merchant_003_doc_index
```

---

## Data Ingestion Process

Each uploaded document undergoes the following operations:

### Step 1 — PDF Parsing

The PDF is parsed using **PyMuPDF**, extracting text while preserving document structure.

---

### Step 2 — Intelligent Chunking

Documents are split into semantically meaningful chunks instead of fixed-length segments.

Benefits include:

- Better retrieval quality
- Reduced context fragmentation
- Improved answer accuracy

---

### Step 3 — Embedding Generation

Each chunk is converted into a high-dimensional vector using **Google Gemini Embeddings**.

These embeddings capture semantic meaning rather than keyword frequency.

---

### Step 4 — Vector Storage

Embeddings are stored in **merchant-specific Qdrant collections**.

This guarantees complete tenant isolation.

---

# 🔍 Query Processing Pipeline

Whenever a user asks a question, the following pipeline executes.

```text
User Question
      │
      ▼
Document Router
      │
      ▼
Selected Document
      │
      ▼
Vector Search (Qdrant)
      │
      ▼
Top-k Retrieved Chunks
      │
      ▼
Guardrail Validation
      │
      ▼
Relevant Context
      │
      ▼
Gemini Prompt
      │
      ▼
Structured JSON
```

---

## Why Document Routing?

Instead of searching every document, the router predicts the most relevant document before retrieval.

Example:

Question:

```
Who owns the company?
```

↓

Predicted document

```
shareholder_register.pdf
```

↓

Semantic Retrieval

↓

Answer Generation

This significantly reduces search space and improves retrieval efficiency.

---

# 📊 Evaluation Pipeline

A complete benchmark and evaluation pipeline was developed to measure system performance.

```text
                    Benchmark Dataset
                   (60 Compliance Questions)
                               │
                               ▼
                  Compliance AI Agent
                               │
                               ▼
              Batch Question Processing
                               │
                               ▼
                Generated Results (.xlsx)
                               │
                               ▼
             Manual Answer Verification
                               │
        ┌──────────────────────┼──────────────────────┐
        ▼                      ▼                      ▼
 Answer Accuracy      Source Attribution      Error Analysis
        │                      │                      │
        └──────────────┬───────┴──────────────┬───────┘
                       ▼                      ▼
              Performance Metrics      Discussion
```

---

## Evaluation Metrics

The following metrics were used to evaluate system performance:

| Metric                      | Description                                |
| --------------------------- | ------------------------------------------ |
| Answer Accuracy             | Percentage of correctly answered questions |
| Source Attribution Accuracy | Correct source document prediction         |
| Hallucination Rate          | Percentage of unsupported responses        |
| Confidence Score            | Average model confidence                   |
| Retrieval Score             | Average semantic similarity score          |
| Response Time               | Average API latency                        |

---

# 📂 Project Structure

```text
compliance-ai-agent/
│
├── app/
│   ├── api/
│   ├── config/
│   ├── embeddings/
│   ├── guardrails/
│   ├── ingestion/
│   ├── retrieval/
│   ├── workflow/
│   ├── llm/
│   └── utils/
│
├── data/
│   └── tenants/
│
├── Evaluation/
│   ├── benchmark_dataset.xlsx
│   ├── benchmark_results.xlsx
│   └── evaluation_notebook.ipynb
│
├── Notebooks/
│
├── Screenshots/
│
├── tests/
│
├── requirements.txt
├── README.md
├── run.py
├── ui.py
└── .env
```

---

## Design Principles

The architecture was designed around the following principles:

- **Scalability** – Supports multiple merchants without data leakage.
- **Modularity** – Each pipeline component can be updated independently.
- **Maintainability** – LangGraph organizes workflow into reusable nodes.
- **Explainability** – Responses include confidence scores and source attribution.
- **Reliability** – Guardrails reduce hallucinations by validating retrieved context before answer generation.

# 🚀 Getting Started

Follow the steps below to run the Compliance AI Agent locally.

---

# 📋 Prerequisites

Before running the project, ensure the following software is installed on your system:

| Software              | Version               |
| --------------------- | --------------------- |
| Python                | 3.10 or later         |
| Docker                | Latest                |
| Git                   | Latest                |
| Qdrant                | Local Docker or Cloud |
| Google Gemini API Key | Required              |

---

# 📥 Clone Repository

```bash
git clone https://github.com/Anurag-Prajapati12/compliance-ai-agent.git

cd compliance-ai-agent
```

---

# 📦 Install Dependencies

Create a virtual environment (recommended):

```bash
python -m venv venv
```

Activate the environment.

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

Install required packages:

```bash
pip install -r requirements.txt
```

---

# ⚙ Configure Environment Variables

Create a `.env` file in the project root.

```env
# Google Gemini
GEMINI_API_KEY=YOUR_GEMINI_API_KEY

# Qdrant
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=YOUR_QDRANT_API_KEY

# Optional
LANGCHAIN_TRACING_V2=true
LANGSMITH_API_KEY=YOUR_LANGSMITH_KEY
```

---

# 🗄 Start Qdrant

## Option 1 — Docker (Recommended)

```bash
docker run -p 6333:6333 qdrant/qdrant
```

---

## Option 2 — Qdrant Cloud

Update your `.env`

```env
QDRANT_URL=https://YOUR_CLUSTER.cloud.qdrant.io

QDRANT_API_KEY=YOUR_API_KEY
```

---

# ▶ Running the Application

Start FastAPI

```bash
python run.py
```

or

```bash
uvicorn app.main:app --reload
```

---

Launch Streamlit

```bash
streamlit run ui.py
```

---

After both services are running

FastAPI

```
http://localhost:8000
```

Streamlit

```
http://localhost:8501
```

---

# 📡 API Documentation

FastAPI automatically generates API documentation.

Swagger UI

```
http://localhost:8000/docs
```

ReDoc

```
http://localhost:8000/redoc
```

---

# 🔎 Query Endpoint

**POST**

```
/query
```

Example Request

```json
{
    "tenant_id":"merchant_001",
    "query":"Who owns the company?"
}
```

Example Response

```json
{
    "answer":"Anna Schneider owns 60% of the company.",

    "confidence":0.91,

    "source":"shareholder_register.pdf",

    "retrieval_score":0.88,

    "response_time":3.42
}
```

---

# 📁 List Tenants

```
GET /tenants
```

Returns all available merchant IDs.

---

# 📄 List Documents

```
GET /documents/{tenant_id}
```

Returns uploaded compliance documents for the selected merchant.

---

# 🖥 Streamlit Dashboard

The Streamlit application provides a user-friendly interface for interacting with the Compliance AI Agent.

Main Features

✅ Merchant Selection

Select which merchant's documents should be queried.

---

✅ Document Browser

Displays all available compliance documents for the selected merchant.

Examples:

- Shareholder Register
- Utility Bill
- Bank Statement
- Business License

---

✅ Single Question Mode

Ask natural language questions such as

```
Who owns the company?

What is the business registration number?

What is the billing period?

When does the insurance expire?
```

The system returns

- Answer
- Confidence Score
- Source File
- Retrieval Score
- Response Time

---

✅ Batch Processing Mode

Upload an Excel file containing multiple questions.

Example

| Question                         |
| -------------------------------- |
| Who owns the company?            |
| What is the registration number? |
| What is the billing period?      |

The system automatically

- Reads every question
- Retrieves context
- Generates answers
- Produces an Excel report

---

Example Output

| Question              | Answer         | Confidence |
| --------------------- | -------------- | ---------- |
| Who owns the company? | Anna Schneider | 0.91       |
| Registration Number   | HRB 45822      | 0.88       |

---

# 📂 Supported Documents

The system currently supports PDF compliance documents including

- Shareholder Register
- Utility Bill
- Bank Statement
- Insurance Policy
- Tax Certificate
- AML Document
- KYC Document
- Business License

Additional document types can be added easily through the ingestion pipeline.

---

# 🔒 Multi-Tenant Architecture

Every merchant has an independent Qdrant collection.

Example

```
merchant_001_docs

merchant_001_doc_index
```

```
merchant_002_docs

merchant_002_doc_index
```

```
merchant_003_docs

merchant_003_doc_index
```

This ensures

- Complete tenant isolation
- Secure document storage
- Independent semantic search
- No cross-merchant retrieval

---

# 🔄 Query Execution Workflow

When a user submits a question, the following workflow executes:

```
User Question
      │
      ▼
Document Router
      │
      ▼
Qdrant Retrieval
      │
      ▼
Guardrail Validation
      │
      ▼
Gemini LLM
      │
      ▼
Structured JSON Response
```

---

# 📊 Output Format

Each response contains

| Field           | Description               |
| --------------- | ------------------------- |
| Answer          | Generated response        |
| Confidence      | Model confidence score    |
| Source          | Source document used      |
| Retrieval Score | Semantic similarity score |
| Response Time   | API latency               |

---

# 📷 Recommended Screenshots

Include the following screenshots in your repository.

```
Screenshots/

├── dashboard.png

├── architecture.png

├── batch_processing.png

├── evaluation_results.png

├── benchmark_dataset.png

├── streamlit_home.png
```

These screenshots provide a visual overview of the system and improve project documentation.

# 📊 Benchmark Evaluation

To objectively evaluate the performance of the Compliance AI Agent, a benchmark dataset consisting of **60 manually created compliance-related questions** was developed. These questions span multiple merchants and document types to simulate realistic enterprise compliance scenarios.

The benchmark evaluates not only the correctness of generated answers but also the quality of document retrieval and overall system performance.

---

# 🧪 Evaluation Methodology

Each benchmark question was processed through the complete Retrieval-Augmented Generation (RAG) pipeline.

The evaluation process consisted of the following stages:

```text
Benchmark Dataset
        │
        ▼
Compliance AI Agent
        │
        ▼
Generated Results (.xlsx)
        │
        ▼
Manual Verification
        │
        ▼
Performance Metrics
```

For every generated response, the following attributes were manually verified:

- Correctness of the generated answer
- Correctness of the retrieved source document
- Confidence score
- Retrieval similarity score
- Response time

Manual evaluation was chosen instead of exact string matching because multiple answers may be semantically correct while differing in wording or formatting.

---

# 📈 Evaluation Metrics

| Metric                      | Value                  |
| --------------------------- | ---------------------- |
| Total Questions             | **60**           |
| Correct Answers             | **54**           |
| Incorrect Answers           | **6**            |
| Answer Accuracy             | **90%**          |
| Source Attribution Accuracy | **90%**          |
| Hallucination Rate          | **10%**          |
| Average Confidence Score    | **0.832**        |
| Average Retrieval Score     | **0.704**        |
| Average Response Time       | **3.58 seconds** |

---

# 📉 Performance Summary

The evaluation demonstrates that the Compliance AI Agent is capable of producing reliable answers for enterprise compliance documents.

### Key Observations

- 90% overall answer accuracy
- 90% correct source attribution
- Low hallucination rate (10%)
- Average response generated in under 4 seconds
- Consistent confidence scores across correctly answered questions
- Stable retrieval performance using semantic search

---

# 📊 Performance Highlights

✔ 60 benchmark questions evaluated

✔ 54 correct responses

✔ 90% Answer Accuracy

✔ 90% Source Attribution Accuracy

✔ 10% Hallucination Rate

✔ Average Confidence Score: **0.832**

✔ Average Retrieval Score: **0.704**

✔ Average Response Time: **3.58 seconds**

✔ Multi-tenant document isolation

✔ Structured JSON API responses

✔ Batch question processing

---

# 🔍 Error Analysis

A detailed error analysis was performed on all incorrectly answered benchmark questions.

### Observations

- Total incorrect responses: **6**
- Most failures occurred because the retrieval stage selected an incorrect document or retrieved insufficient context.
- When the correct document was successfully retrieved, the language model consistently generated accurate answers.

This indicates that the **primary limitation of the current system lies in document retrieval rather than answer generation**.

Future improvements should therefore focus on improving retrieval quality using advanced retrieval techniques such as hybrid search and re-ranking.

---

# 💬 Discussion

The Compliance AI Agent achieved strong performance across a diverse benchmark dataset while maintaining grounded responses through Retrieval-Augmented Generation.

The integration of semantic search, document routing, and guardrail validation significantly reduced hallucinations and ensured that responses remained supported by retrieved evidence.

The benchmark results demonstrate that combining document routing with semantic retrieval provides an efficient approach for querying enterprise compliance documents.

Although retrieval errors remain the primary source of incorrect answers, the modular architecture makes it straightforward to improve retrieval performance without redesigning the entire system.

---

# ⚠ Current Limitations

The current implementation has several known limitations:

- Retrieval is limited to a fixed number of document chunks.
- Batch processing is currently sequential.
- Authentication and authorization are not implemented.
- Free-tier Gemini API quotas can slow large benchmark runs.
- Only PDF compliance documents are currently supported.
- Hybrid retrieval and re-ranking are not yet implemented.

---


# 📂 Sample Dataset

This repository includes a sample compliance dataset containing **30 PDF documents** across multiple fictional merchants.

The dataset includes representative compliance documents such as:

- Shareholder Registers
- Utility Bills
- Bank Statements
- Business Registration Certificates
- Insurance Policies
- Tax Documents

These documents are used to demonstrate document ingestion, semantic retrieval, benchmarking, and evaluation of the Compliance AI Agent.

The dataset is intended solely for educational and demonstration purposes.


# 🚀 Future Improvements

The following enhancements are planned for future versions of the project.

## Retrieval

- Hybrid Retrieval (BM25 + Vector Search)
- Cross-Encoder Re-ranking
- Multi-document Retrieval
- Metadata-aware Retrieval

---

## AI Improvements

- Multiple LLM Support
- Local LLM Integration
- Response Citation Generation
- Explainable Retrieval

---

## Backend

- Authentication (JWT)
- Role-Based Access Control (RBAC)
- Docker Compose Deployment
- Kubernetes Deployment
- Redis Response Cache
- Background Batch Processing
- Async APIs

---

## Dashboard

- Analytics Dashboard
- Confidence Distribution Charts
- Query History
- Merchant Activity Monitoring
- User Management
- Document Upload Interface

---

## Evaluation

- Larger Benchmark Dataset
- Automated Evaluation Pipeline
- Precision / Recall Analysis
- Retrieval Benchmarking
- LLM Comparison Studies

---

# 📚 Technologies Used

- Python
- FastAPI
- Streamlit
- LangChain
- LangGraph
- Google Gemini
- Gemini Embeddings
- Qdrant Vector Database
- PyMuPDF
- Pandas
- NumPy
- PyTest

---

# 🙏 Acknowledgements

This project was developed as a portfolio project to explore modern Retrieval-Augmented Generation (RAG) systems for enterprise compliance document analysis.

Special thanks to the open-source communities behind:

- LangChain
- LangGraph
- Qdrant
- FastAPI
- Streamlit
- Google Gemini

whose tools made this project possible.

---

# 👨‍💻 Author

**Anurag Prajapati**

B.Tech Computer Science (AI & ML)

Amity University Greater Noida

### GitHub

https://github.com/Anurag-Prajapati12

### LinkedIn

https://www.linkedin.com/in/anurag-prajapati-228b21292

---

# 📄 License

This project is licensed under the **MIT License**.

You are free to use, modify, and distribute this project under the terms of the MIT License.

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Feedback, suggestions, and contributions are always welcome!

---

<p align="center">

⭐ **If you like this project, don't forget to star the repository!** ⭐

</p>

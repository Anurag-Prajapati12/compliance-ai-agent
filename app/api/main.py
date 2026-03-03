from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.agent.workflow import build_graph
from app.vectorstore.qdrant_connection import get_qdrant_client

app = FastAPI(title="Compliance AI Agent")

# Compile graph once at startup
graph = build_graph()


# -------- Request Schema --------
class QueryRequest(BaseModel):
    tenant_id: str
    query: str


# -------- Response Schema --------
class QueryResponse(BaseModel):
    answer: str
    confidence: float

@app.post("/query", response_model=QueryResponse)
def query_agent(request: QueryRequest):

    if not request.tenant_id or not request.query:
        raise HTTPException(status_code=400, detail="Invalid input")

    result = graph.invoke({
        "query": request.query,
        "tenant_id": request.tenant_id,
        "document_id": None,
        "retrieved_chunks": None,
        "validation_passed": None,
        "final_answer": None,
        "confidence": None
    })

    if result.get("final_answer") is None:
        raise HTTPException(status_code=500, detail="Agent failed")

    return QueryResponse(
        answer=result["final_answer"],
        confidence=result["confidence"]
    )

client = get_qdrant_client()
@app.get("/tenants")
def get_tenants():
    collections = client.get_collections().collections
    
    tenants = []
    for col in collections:
        name = col.name
        if name.endswith("_doc_index"):
            tenant_id = name.replace("_doc_index", "")
            tenants.append(tenant_id)
    
    return {"tenants": tenants}
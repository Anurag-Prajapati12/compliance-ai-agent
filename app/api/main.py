from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.agent.workflow import build_graph
from app.vectorstore.qdrant_connection import get_qdrant_client
import time 
import traceback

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
    source: str
    response_time: float
    retrieval_score: float

@app.post("/query", response_model=QueryResponse)
def query_agent(request: QueryRequest):

    if not request.tenant_id or not request.query:
        raise HTTPException(status_code=400, detail="Invalid input")

    start_time = time.perf_counter() # start timer

    try:
        result = graph.invoke({
            "query": request.query,
            "tenant_id": request.tenant_id,
            "document_id": None,
            "retrieved_chunks": None,
            "validation_passed": None,
            "retrieval_score": None,
            "final_answer": None,
            "confidence": None
        })
    except Exception as e:
        end_time = time.perf_counter() # end timer
        response_time  = round(end_time - start_time, 3)
        print(f"Failed after {response_time} seconds")
        print("Exception:", repr(e))
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
    
    end_time = time.perf_counter() # end timer
    response_time  = round(end_time - start_time, 3)

    if result.get("final_answer") is None:
        raise HTTPException(status_code=500, detail="Agent failed")

    return QueryResponse(
        answer = result["final_answer"],
        confidence = result["confidence"],
        source = result["document_id"],
        response_time = response_time,
        retrieval_score = result["retrieval_score"]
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
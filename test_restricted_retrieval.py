from app.retrieval.retriever import retrieve_chunks
from app.routing.document_router import route_document

tenant_id = "merchant_001"
query = "what are the shareholder names ? "

doc_id = route_document(query,tenant_id)
print("selected document", doc_id)

results = retrieve_chunks(query,tenant_id,doc_id)

for r in results.points:
    print("Page:", r.payload["page"])
    print("Content:", r.payload["content"])
    print("------")
from app.routing.document_router import route_document
from app.retrieval.retriever import retrieve_chunks
from app.retrieval.guardrails import validate_retrieval

tenant_id = "merchant_001"
query = "sharholder registration number"

doc_id = route_document(query, tenant_id)
print("Selected Document:", doc_id)

results = retrieve_chunks(query, tenant_id, doc_id)

is_valid, data = validate_retrieval(results)

if not is_valid:
    print("Guardrail Blocked:", data)
else:
    print("Guardrail Passed")
    for r in data:
        print("Score:", r.score)
        print("Content:", r.payload["content"])
        print("-----")
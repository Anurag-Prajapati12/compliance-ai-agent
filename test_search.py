from app.vectorstore.qdrant_collections import get_collection_name
from app.vectorstore.qdrant_connection import get_qdrant_client
from app.llm.client import get_embedding

tenant_id = "merchant_001"
collection_name = get_collection_name(tenant_id)

client = get_qdrant_client()

query = "summary of activity"
query_vector = get_embedding(query)

results = client.query_points(
    collection_name=collection_name,
    query=query_vector,
    limit=1
)
print(type(results))
for r in results.points:
    print("Page:", r.payload["page"])
    print("Content:", r.payload["content"])
    print("------")
    print(r)
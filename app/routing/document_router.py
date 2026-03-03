from app.vectorstore.qdrant_connection import get_qdrant_client
from app.vectorstore.qdrant_collections import get_doc_index_name
from app.llm.client import get_embedding

def route_document(query: str, tenant_id: str):
    client = get_qdrant_client()
    doc_index_name = get_doc_index_name(tenant_id)

    query_vector = get_embedding(query)

    results = client.query_points(
        collection_name=doc_index_name,
        query=query_vector,
        limit=1
    )

    if not results:
        return None

    return results.points[0].payload["document_id"]
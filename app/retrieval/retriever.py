from app.vectorstore.qdrant_connection import get_qdrant_client
from app.vectorstore.qdrant_collections import get_collection_name
from app.llm.client import get_embedding


def retrieve_chunks(query: str, tenant_id: str, document_id: str, limit: int = 5):
    client = get_qdrant_client()
    collection_name = get_collection_name(tenant_id)

    query_vector = get_embedding(query)

    results = client.query_points(
        collection_name=collection_name,
        query=query_vector,
        limit=limit,
        query_filter={
            "must": [
                {
                    "key": "document_id",
                    "match": {"value": document_id}
                }
            ]
        }
    )

    return results.points
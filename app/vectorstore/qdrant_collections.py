from qdrant_client.models import VectorParams, Distance
from .qdrant_connection import get_qdrant_client

def get_collection_name(tenant_id: str) -> str:
    return f"{tenant_id}_docs" 

def create_collection_if_not_exists(tenant_id: str, vector_size:int = 3072):
    client = get_qdrant_client()
    collection_name = get_collection_name(tenant_id)

    existing = client.get_collections().collections
    existing_names = [col.name for col in existing]

    if collection_name not in existing_names:
        client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE,
            ),
        )
        print(f"Created Collection {collection_name}")
    else:
        print(f"Collection already exist {collection_name}")

def get_doc_index_name(tenant_id: str):
    return f"{tenant_id}_doc_index"

def create_doc_index_if_not_exists(tenant_id: str,vector_size: int = 3072):
    client = get_qdrant_client()
    collection_name = get_doc_index_name(tenant_id)

    existing = client.get_collections().collections
    existing_names = [col.name for col in existing]

    if collection_name not in existing_names:
        client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE
            )
        )
        print(f"Created doc index {collection_name}")
    else:
        print(f"Doc index already exist {collection_name}")
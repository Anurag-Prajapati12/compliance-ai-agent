import uuid
from app.vectorstore.qdrant_collections import get_collection_name, create_collection_if_not_exists
from app.vectorstore.qdrant_connection import get_qdrant_client
from app.llm.client import get_embedding

tenant_id = "merchant_001"

create_collection_if_not_exists(tenant_id)

client = get_qdrant_client()
collection_name = get_collection_name(tenant_id)

text = "Business license expires on 31 March 2027."
vector = get_embedding(text)

client.upsert(
    collection_name=collection_name,
    points=[
        {
            "id": str(uuid.uuid4()),
            "vector": vector,
            "payload": {
                "tenant_id": tenant_id,
                "document_id": "license_2024",
                "content": text
            }
        }
    ]
)

print("Vector inserted successfully.")
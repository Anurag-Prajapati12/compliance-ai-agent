from app.vectorstore.qdrant_connection import get_qdrant_client

client = get_qdrant_client()

collections = client.get_collections().collections

print(collections)
import uuid
from app.vectorstore.qdrant_collections import create_collection_if_not_exists, get_collection_name
from app.vectorstore.qdrant_collections import create_doc_index_if_not_exists, get_doc_index_name
from app.vectorstore.qdrant_connection import get_qdrant_client
from app.llm.client import get_embedding
from app.ingestion.loader import extract_structured_blocks
from app.ingestion.chunker import chunk_by_blocks

def ingest_pdf(file_path: str, tenant_id: str, document_id: str):
    print("Extracting structured blocks...")
    structured_pages = extract_structured_blocks(file_path)

    print("Creating semantic chunk...")
    chunks = chunk_by_blocks(structured_pages)

    print("Creating collection if needed...")
    create_collection_if_not_exists(tenant_id,vector_size = 3072)

    client = get_qdrant_client()
    collection_name = get_collection_name(tenant_id)

    print("Generatings embeddings and storing...")

    points = []
    for chunk in chunks:
        embedding = get_embedding(chunk["text"])

        points.append({
            "id": str(uuid.uuid4()),
            "vector": embedding,
            "payload": {
                "tenant_id": tenant_id,
                "document_id": document_id,
                "page": chunk["page"],
                "content": chunk["text"]
            }
        })
    client.upsert(
        collection_name=collection_name,
        points=points
    )
    print(f"Ingestion complete. Stored {len(points)} chunks.")

    #document index entry
    create_document_index_entry(tenant_id, document_id, chunks)



def create_document_index_entry(tenant_id: str, document_id: str, chunks):
    client = get_qdrant_client()

    doc_index_name = get_doc_index_name(tenant_id)
    create_doc_index_if_not_exists(tenant_id, vector_size=3072)

    # Simple document summary (can improve later)
    combined_text = " ".join([chunk["text"] for chunk in chunks[:10]])

    embedding = get_embedding(combined_text)

    client.upsert(
        collection_name=doc_index_name,
        points=[{
            "id": str(uuid.uuid4()),
            "vector": embedding,
            "payload": {
                "tenant_id": tenant_id,
                "document_id": document_id
            }
        }]
    )

    print("Document index entry created.")
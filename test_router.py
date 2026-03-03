from app.routing.document_router import route_document

tenant_id = "merchant_001"

query = "what are the shareholder names?"

doc_id = route_document(query, tenant_id)

print("Selected document:", doc_id)
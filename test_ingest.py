from app.ingestion.pipeline import ingest_pdf

ingest_pdf(
    file_path="data/tenants/merchant_001/shareholder_register.pdf",
    tenant_id="merchant_001",
    document_id="shareholder_register.pdf"
)

from pathlib import Path

from app.ingestion.pipeline import ingest_pdf

tenant_id = "merchant_003"
pdf_folder = Path("data/tenants/merchant_003")

for pdf_file in pdf_folder.glob("*.pdf"):
    print("=" * 60)
    print(f"Ingesting: {pdf_file.name}")

    ingest_pdf(
        file_path=str(pdf_file),
        tenant_id=tenant_id,
        document_id=pdf_file.name
    )

print("=" * 60)
print("All PDFs ingested successfully!")
# app/ingestion/chunker.py

from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_by_blocks(structured_pages):
    """
    Simple, robust chunker using LangChain RecursiveCharacterTextSplitter.

    - Merges page text first
    - Preserves context
    - Works for structured & unstructured PDFs
    - Avoids over-fragmentation
    """

    if not structured_pages:
        return []

    # -----------------------------------------
    # 1️⃣ Merge all blocks per page
    # -----------------------------------------
    page_texts = []

    for page_blocks in structured_pages:
        # Sort blocks top-to-bottom
        sorted_blocks = sorted(page_blocks, key=lambda b: b["bbox"][1])

        page_text = "\n".join(
            block["text"].strip()
            for block in sorted_blocks
            if block["text"].strip()
        )

        if page_text:
            page_texts.append({
                "page": page_blocks[0]["page"],
                "text": page_text
            })

    # -----------------------------------------
    # 2️⃣ Initialize Text Splitter
    # -----------------------------------------
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,          # Good for compliance PDFs
        chunk_overlap=150,       # Preserve header-table context
        separators=["\n\n", "\n", ".", " "],
    )

    # -----------------------------------------
    # 3️⃣ Split Pages into Chunks
    # -----------------------------------------
    chunks = []

    for page_data in page_texts:
        splits = splitter.create_documents([page_data["text"]])

        for doc in splits:
            chunk_text = doc.page_content.strip()

            if not chunk_text:
                continue

            chunks.append({
                "page": page_data["page"],
                "text": chunk_text
            })

    return chunks
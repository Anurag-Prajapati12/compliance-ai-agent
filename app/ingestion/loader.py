import fitz #PyMuPDF

def extract_structured_blocks(file_path: str):
    doc = fitz.open(file_path)
    structured_pages = [] # list of page_block lists

    for page_number, page in enumerate(doc):
        blocks = page.get_text("blocks")

        page_blocks = [] # list of every block in single page
        for block in blocks:
            x0, y0, x1, y1, text, block_no, block_type = block

            if text.strip():  # remove empty blocks
                page_blocks.append({
                    "page": page_number + 1,
                    "bbox": (x0, y0, x1, y1),
                    "text": text.strip()
                })

        structured_pages.append(page_blocks)

    return structured_pages
    
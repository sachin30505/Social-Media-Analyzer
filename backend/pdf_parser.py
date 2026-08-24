import pymupdf


def extract_pdf_text(file_path):
    """Return readable text from every page, preserving paragraph breaks."""
    with pymupdf.open(file_path) as document:
        pages = [page.get_text("text").strip() for page in document]
    return "\n\n".join(page for page in pages if page).strip()

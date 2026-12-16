import pymupdf


def extract_pdf_pages(file_bytes):

    """
    Extract text from each PDF page.

    Returns:
        List of dictionaries containing page text and metadata.
    """

    pages = []

    pdf = pymupdf.open(
    stream=file_bytes,
    filetype="pdf"
    )

    for page_number, page in enumerate(pdf):

        text = page.get_text("text").strip()

        if not text:
            continue

        pages.append({
            "page_number": page_number + 1,
            "text": text
        })

    pdf.close()

    return pages
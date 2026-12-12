import io
import pdfplumber


def extract_pdf_content(pdf_bytes: bytes):
    """
    Extract text from PDF bytes without saving the PDF to disk.
    """

    extracted_pages = []

    pdf_stream = io.BytesIO(pdf_bytes)

    with pdfplumber.open(pdf_stream) as pdf:

        for page_index, page in enumerate(pdf.pages):

            page_content = page.extract_text() or ""

            extracted_pages.append({
                "page_number": page_index + 1,
                "content": page_content,
                "metadata": {}
            })

    return extracted_pages
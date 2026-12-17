import fitz


def extract_resume_text(pdf_path: str) -> str:

    document = fitz.open(pdf_path)

    extracted_text = ""

    for page in document:
        extracted_text += page.get_text() + "\n"

    document.close()

    if not extracted_text.strip():
        raise ValueError(
            "No text extracted. The PDF may be scanned or image-based."
        )

    return extracted_text
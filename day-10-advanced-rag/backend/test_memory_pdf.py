from pathlib import Path

from app.ingestion.pdf_loader import extract_pdf_content


PDF_PATH = Path(
    "../../day-09-pdf-rag/backend/data/uploads/03d81850-2c87-40be-b1ea-b085753f74c3.pdf"
)

with open(PDF_PATH, "rb") as file:
    pdf_bytes = file.read()

pages = extract_pdf_content(pdf_bytes)

print("\nPDF EXTRACTION TEST")
print("-------------------")

print("Total pages:", len(pages))

for page in pages[:2]:
    print(f"\nPage {page['page_number']}:")
    print(page["content"][:300])

print("\nIn-memory PDF extraction successful!")
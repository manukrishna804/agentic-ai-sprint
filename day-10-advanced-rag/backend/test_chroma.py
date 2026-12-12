from pathlib import Path

from app.ingestion.pdf_loader import extract_pdf_content

from app.ingestion.text_splitter import split_documents

from app.retrieval.vector_store import (
    add_documents,
    search_documents
)


# Find uploaded PDF

upload_dir = Path("data/uploads")

pdf_files = list(upload_dir.glob("*.pdf"))

if not pdf_files:

    print("No PDF found!")

    exit()


pdf_path = pdf_files[0]

document_id = pdf_path.stem


# Step 1: Extract PDF

pages = extract_pdf_content(str(pdf_path))

print("PDF Pages:", len(pages))


# Step 2: Split PDF

chunks = split_documents(
    pages,
    document_id,
    pdf_path.name
)

print("Total Chunks:", len(chunks))


# Step 3: Store in ChromaDB

stored_count = add_documents(chunks)

print("\nStored Chunks:", stored_count)


# Step 4: Search

question = input("\nEnter your question: ")

results = search_documents(question, k=4)


# Step 5: Display results

print("\nRETRIEVED RESULTS")

for index, result in enumerate(results, start=1):

    print(f"\nResult {index}")

    print("Content:", result["content"])

    print("Page:", result["metadata"]["page_number"])

    print("Distance:", result["distance"])
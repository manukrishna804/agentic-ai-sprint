from pathlib import Path

from app.ingestion.pdf_loader import extract_pdf_content
from app.ingestion.text_splitter import split_documents
from app.ingestion.embedding import get_embedding_model


# Find an uploaded PDF

upload_dir = Path("data/uploads")

pdf_files = list(upload_dir.glob("*.pdf"))

if not pdf_files:

    print("No PDF found. Upload a PDF first.")

    exit()


# Select first PDF

pdf_path = pdf_files[0]

print("\nProcessing PDF:", pdf_path.name)


# Step 1: Extract PDF content

pages = extract_pdf_content(str(pdf_path))

print("\nTotal Pages:", len(pages))


# Step 2: Generate document ID

document_id = pdf_path.stem


# Step 3: Split documents

chunks = split_documents(
    pages,
    document_id,
    pdf_path.name
)

print("\nTotal Chunks:", len(chunks))


# Display first chunk

print("\nFirst Chunk:")
print(chunks[0].page_content)


# Display metadata

print("\nFirst Chunk Metadata:")
print(chunks[0].metadata)


# Step 4: Generate embeddings

embedding_model = get_embedding_model()

texts = [chunk.page_content for chunk in chunks]

vectors = embedding_model.embed_documents(texts)


# Step 5: Verify embeddings

print("\nEmbedding Generated Successfully!")

print("Total Embeddings:", len(vectors))

print("Embedding Dimensions:", len(vectors[0]))

print("\nFirst Embedding:")
print(vectors[0][:10])
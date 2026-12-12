from langchain_core.documents import Document

from app.retrieval.bm25_retriever import (
    add_to_bm25_index,
    search_bm25,
    delete_bm25_index
)


document_id = "test_document_001"

chunks = [
    Document(
        page_content="Python is widely used in artificial intelligence.",
        metadata={
            "document_id": document_id,
            "chunk_id": "chunk_1",
            "page_number": 1
        }
    ),
    Document(
        page_content="Machine learning algorithms learn patterns from data.",
        metadata={
            "document_id": document_id,
            "chunk_id": "chunk_2",
            "page_number": 2
        }
    ),
    Document(
        page_content="React is a JavaScript library for building user interfaces.",
        metadata={
            "document_id": document_id,
            "chunk_id": "chunk_3",
            "page_number": 3
        }
    )
]


# Create BM25 index
add_to_bm25_index(chunks)


# Search
results = search_bm25(
    question="machine learning algorithms",
    document_id=document_id,
    k=2
)


print("\nBM25 Search Results:")

for result in results:
    print("\nContent:", result["content"])
    print("Score:", result["bm25_score"])


# Delete index
delete_bm25_index(document_id)
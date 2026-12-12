import chromadb
from functools import lru_cache
from langchain_chroma import Chroma

from app.ingestion.embedding import get_embedding_model

from app.retrieval.bm25_retriever import (
    add_to_bm25_index,
    delete_bm25_index
)


COLLECTION_NAME = "documind_session_documents"


@lru_cache(maxsize=1)
def get_vector_store():
    """
    Create an in-memory ChromaDB vector store.

    No persistent database files are created.
    Data exists only while the backend process is running.
    """

    print("Initializing in-memory ChromaDB...")

    embedding_model = get_embedding_model()

    client = chromadb.EphemeralClient()

    vector_store = Chroma(
        client=client,
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
    )

    return vector_store


def add_documents(chunks):
    """
    Add document chunks to both ChromaDB and BM25 indexes.
    """

    if not chunks:
        return 0

    vector_store = get_vector_store()

    ids = [
        chunk.metadata["chunk_id"]
        for chunk in chunks
    ]

    # 1. Add chunks to ChromaDB vector index
    vector_store.add_documents(
        documents=chunks,
        ids=ids
    )

    # 2. Add chunks to BM25 keyword index
    add_to_bm25_index(chunks)

    print("Document indexed in ChromaDB and BM25.")

    return len(chunks)


def search_documents(
    question: str,
    document_id: str,
    k: int = 4
):
    """
    Retrieve relevant chunks using vector similarity search.
    """

    vector_store = get_vector_store()

    results = vector_store.similarity_search_with_score(
        query=question,
        k=k,
        filter={
            "document_id": document_id
        }
    )

    retrieved_chunks = []

    for document, score in results:

        retrieved_chunks.append({
            "content": document.page_content,
            "metadata": document.metadata,
            "distance": score
        })

    return retrieved_chunks


def delete_document(document_id: str):
    """
    Delete document chunks from both ChromaDB and BM25 indexes.
    """

    vector_store = get_vector_store()

    # 1. Delete from ChromaDB
    vector_store.delete(
        where={
            "document_id": document_id
        }
    )

    # 2. Delete from BM25
    delete_bm25_index(document_id)

    print(f"Deleted document data: {document_id}")
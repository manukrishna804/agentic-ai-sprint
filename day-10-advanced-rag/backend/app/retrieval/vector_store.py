import chromadb
from functools import lru_cache
from langchain_chroma import Chroma

from app.ingestion.embedding import get_embedding_model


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
    """Add document chunks to the in-memory vector store."""

    vector_store = get_vector_store()

    ids = [
        chunk.metadata["chunk_id"]
        for chunk in chunks
    ]

    vector_store.add_documents(
        documents=chunks,
        ids=ids
    )

    return len(chunks)


def search_documents(
    question: str,
    document_id: str,
    k: int = 4
):
    """Retrieve relevant chunks belonging to a document."""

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
    """Delete all chunks associated with a document."""

    vector_store = get_vector_store()

    vector_store.delete(
        where={
            "document_id": document_id
        }
    )

    print(f"Deleted document data: {document_id}")
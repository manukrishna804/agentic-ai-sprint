from langchain_chroma import Chroma

from app.ingestion.embedding import get_embedding_model


CHROMA_DB_PATH = "chroma_db"

COLLECTION_NAME = "documind_documents"


def get_vector_store():

    embedding_model = get_embedding_model()

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=CHROMA_DB_PATH
    )


def add_documents(chunks):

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
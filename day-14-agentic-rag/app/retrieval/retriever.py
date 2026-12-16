
from app.ingestion.embeddings import EmbeddingGenerator
from app.retrieval.vector_store import VectorStore


class Retriever:
    """
    Retrieves relevant document chunks from the
    session-specific ChromaDB vector store.
    """

    def __init__(
        self,
        embedding_model=None,
        vector_store=None
    ):

        # Reuse existing instances when provided
        self.embedding_model = (
            embedding_model
            if embedding_model is not None
            else EmbeddingGenerator()
        )

        self.vector_store = (
            vector_store
            if vector_store is not None
            else VectorStore()
        )

    # --------------------------------------------------
    # 1. Retrieve Relevant Documents
    # --------------------------------------------------

    def retrieve(self, query, top_k=5):

        if not query or not query.strip():
            return []

        # Convert query into embedding
        query_embedding = (
            self.embedding_model.generate_query_embedding(
                query
            )
        )

        # Search current session's vector store
        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        return results

    # --------------------------------------------------
    # 2. Get Stored Document Count
    # --------------------------------------------------

    def get_document_count(self):

        return self.vector_store.get_document_count()

    # --------------------------------------------------
    # 3. Clear Current Session Documents
    # --------------------------------------------------

    def clear_documents(self):

        return self.vector_store.clear_documents()

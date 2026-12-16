from app.ingestion.embeddings import EmbeddingGenerator
from app.retrieval.vector_store import VectorStore


class Retriever:

    def __init__(self):

        self.embedding_model = EmbeddingGenerator()

        self.vector_store = VectorStore()


    def retrieve(
        self,
        query,
        top_k=5
    ):

        # Step 1: Convert query into embedding

        query_embedding = (
            self.embedding_model.generate_query_embedding(
                query
            )
        )

        # Step 2: Search ChromaDB

        results = self.vector_store.search(

            query_embedding=query_embedding,

            top_k=top_k

        )

        return results
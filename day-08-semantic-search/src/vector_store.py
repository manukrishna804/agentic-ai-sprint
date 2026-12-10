import faiss
import numpy as np


class VectorStore:

    def __init__(self, dimension):
        self.dimension = dimension

        # Create FAISS index
        self.index = faiss.IndexFlatIP(dimension)

    def add_embeddings(self, embeddings):

        embeddings = np.array(
            embeddings,
            dtype="float32"
        ).copy()

        # Normalize vectors for cosine similarity
        faiss.normalize_L2(embeddings)

        self.index.add(embeddings)

        print("Embeddings added to FAISS successfully!")

    def search(self, query_embedding, top_k=5):

        query_embedding = np.array(
            query_embedding,
            dtype="float32"
        ).reshape(1, -1).copy()

        # Normalize query vector
        faiss.normalize_L2(query_embedding)

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        return scores, indices

    def total_vectors(self):
        return self.index.ntotal
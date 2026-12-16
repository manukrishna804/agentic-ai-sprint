import chromadb

from app.config import settings


class VectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=settings.CHROMA_DB_PATH
        )

        self.collection = self.client.get_or_create_collection(
            name="documind_documents",
            metadata={"hnsw:space": "cosine"}
        )

    # Store document chunks and embeddings
    def add_documents(
        self,
        chunks,
        embeddings,
        filename
    ):

        ids = []
        documents = []
        metadatas = []

        for index, chunk in enumerate(chunks):

            ids.append(
                f"{filename}_{chunk['page_number']}_{chunk['chunk_index']}"
            )

            documents.append(chunk["text"])

            metadatas.append({
                "source": filename,
                "page_number": chunk["page_number"],
                "chunk_index": chunk["chunk_index"]
            })

        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

        return len(ids)

    # Get total stored chunks
    def get_document_count(self):

        return self.collection.count()

    # Semantic similarity search
    def search(
        self,
        query_embedding,
        top_k=5
    ):

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=min(
                top_k,
                self.collection.count()
            ),
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        retrieved_documents = []

        if not results["documents"]:
            return retrieved_documents

        for i in range(len(results["documents"][0])):

            retrieved_documents.append({

                "text": results["documents"][0][i],

                "metadata": results["metadatas"][0][i],

                "distance": results["distances"][0][i]

            })

        return retrieved_documents

import hashlib
import chromadb

from app.config import settings


class VectorStore:
    """
    Session-based temporary vector storage using ChromaDB.

    Documents are stored in memory and are not persisted
    to the local filesystem.
    """

    def __init__(self, session_id="default"):

        self.session_id = str(session_id)

        # Create an in-memory ChromaDB client
        self.client = chromadb.EphemeralClient()

        # Generate a valid, session-specific collection name
        session_hash = hashlib.md5(
            self.session_id.encode()
        ).hexdigest()[:12]

        self.collection_name = f"documind_{session_hash}"

        # Get or create the session-specific collection
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={
                "hnsw:space": "cosine",
                "session_id": self.session_id
            }
        )

    # --------------------------------------------------
    # 1. Add Documents
    # --------------------------------------------------

    def add_documents(
        self,
        chunks,
        embeddings,
        source_name
    ):

        if not chunks:
            return 0

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Number of chunks and embeddings must match."
            )

        ids = []
        documents = []
        metadatas = []

        for index, chunk in enumerate(chunks):

            text = chunk["text"]

            page_number = chunk.get(
                "page_number", 0
            )

            chunk_index = chunk.get(
                "chunk_index", index
            )

            # Generate deterministic document ID
            unique_string = (
                f"{self.session_id}|"
                f"{source_name}|"
                f"{page_number}|"
                f"{chunk_index}|"
                f"{text}"
            )

            document_id = hashlib.sha256(
                unique_string.encode("utf-8")
            ).hexdigest()

            ids.append(document_id)

            documents.append(text)

            metadatas.append({
                "source": source_name,
                "page_number": int(page_number),
                "chunk_index": int(chunk_index)
            })

        # Insert or update documents
        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

        return len(chunks)

    # --------------------------------------------------
    # 2. Search Documents
    # --------------------------------------------------

    def search(
        self,
        query_embedding,
        top_k=5
    ):

        # Handle empty collection
        if self.collection.count() == 0:
            return []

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

        documents = []

        retrieved_texts = results.get(
            "documents", [[]]
        )

        retrieved_metadatas = results.get(
            "metadatas", [[]]
        )

        retrieved_distances = results.get(
            "distances", [[]]
        )

        if not retrieved_texts or not retrieved_texts[0]:
            return []

        for text, metadata, distance in zip(
            retrieved_texts[0],
            retrieved_metadatas[0],
            retrieved_distances[0]
        ):

            documents.append({
                "text": text,
                "metadata": metadata,
                "distance": distance
            })

        return documents

    # --------------------------------------------------
    # 3. Get Document Count
    # --------------------------------------------------

    def get_document_count(self):

        return self.collection.count()

    # --------------------------------------------------
    # 4. Clear Current Session Documents
    # --------------------------------------------------

    def clear_documents(self):

        self.client.delete_collection(
            name=self.collection_name
        )

        # Recreate an empty collection
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={
                "hnsw:space": "cosine",
                "session_id": self.session_id
            }
        )

        return True

    # --------------------------------------------------
    # 5. Delete Current Session Collection
    # --------------------------------------------------

    def delete_session(self):

        self.client.delete_collection(
            name=self.collection_name
        )

        return True

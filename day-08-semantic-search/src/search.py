from data_loader import load_documents
from embeddings import load_embedding_model, generate_embeddings
from vector_store import VectorStore


# 1. Load documents
documents = load_documents()

texts = [doc["text"] for doc in documents]

print("Total documents loaded:", len(texts))


# 2. Load embedding model
model = load_embedding_model()


# 3. Generate document embeddings
embeddings = generate_embeddings(texts, model)

print("Embedding shape:", embeddings.shape)


# 4. Create FAISS vector store
dimension = embeddings.shape[1]

vector_store = VectorStore(dimension)

vector_store.add_embeddings(embeddings)

print("Total vectors stored:", vector_store.total_vectors())


# 5. Search using a query
query = "How can computers understand human language?"

query_embedding = generate_embeddings([query], model)

scores, indices = vector_store.search(
    query_embedding,
    top_k=5
)


# 6. Display search results
print("\nUser Query:", query)
print("\nTop 5 Search Results:\n")

for rank, (score, idx) in enumerate(
    zip(scores[0], indices[0]), start=1
):

    print(f"Rank: {rank}")
    print("Document ID:", documents[idx]["id"])
    print("Document:", documents[idx]["text"])
    print("Similarity Score:", round(float(score), 4))
    print("-" * 60)
import time

from data_loader import load_documents
from embeddings import load_embedding_model, generate_embeddings
from vector_store import VectorStore


# Load dataset
documents = load_documents()
texts = [doc["text"] for doc in documents]

# Models to compare
models = [
    "all-MiniLM-L6-v2",
    "all-mpnet-base-v2"
]

# Common search query
query = "How can computers understand human language?"

for model_name in models:

    print("\n" + "=" * 60)
    print("MODEL:", model_name)
    print("=" * 60)

    # Load model
    model = load_embedding_model(model_name)

    # Measure embedding generation time
    start_time = time.perf_counter()

    embeddings = generate_embeddings(texts, model)

    indexing_time = time.perf_counter() - start_time

    # Create FAISS index
    dimension = embeddings.shape[1]

    vector_store = VectorStore(dimension)
    vector_store.add_embeddings(embeddings)
    # Measure FAISS index size
    index_size_bytes = vector_store.index.ntotal * dimension * 4

    index_size_kb = index_size_bytes / 1024

    print("Index size:", round(index_size_kb, 2), "KB")

    # Generate query embedding
    query_embedding = generate_embeddings([query], model)

    # Search
    start_search = time.perf_counter()

    scores, indices = vector_store.search(
        query_embedding,
        top_k=5
    )

    search_time = (time.perf_counter() - start_search) * 1000

    # Display metrics
    print("Embedding dimensions:", dimension)
    print("Indexing time:", round(indexing_time, 4), "seconds")
    print("Search latency:", round(search_time, 4), "ms")

    print("\nTop 5 Results:")

    for rank, (score, idx) in enumerate(
        zip(scores[0], indices[0]), start=1
    ):
        print(f"\nRank {rank}")
        print("Document:", documents[idx]["text"])
        print("Similarity:", round(float(score), 4))
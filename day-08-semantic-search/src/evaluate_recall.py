import json
import time
from pathlib import Path

from data_loader import load_documents
from embeddings import load_embedding_model, generate_embeddings
from vector_store import VectorStore
from results_logger import save_results


# --------------------------------------------------
# 1. Load documents
# --------------------------------------------------

documents = load_documents()
texts = [doc["text"] for doc in documents]

print("Total documents loaded:", len(documents))


# --------------------------------------------------
# 2. Load evaluation queries
# --------------------------------------------------

project_dir = Path(__file__).resolve().parent.parent

query_file = project_dir / "data" / "queries.json"

with open(query_file, "r", encoding="utf-8") as file:
    queries = json.load(file)

print("Total evaluation queries:", len(queries))


# --------------------------------------------------
# 3. Models to evaluate
# --------------------------------------------------

models = [
    "all-MiniLM-L6-v2",
    "all-mpnet-base-v2"
]

benchmark_results = []


# --------------------------------------------------
# 4. Evaluate each model
# --------------------------------------------------

for model_name in models:

    print("\n" + "=" * 65)
    print("MODEL:", model_name)
    print("=" * 65)

    # Load embedding model
    model = load_embedding_model(model_name)

    # Measure document embedding generation time
    indexing_start = time.perf_counter()

    embeddings = generate_embeddings(texts, model)

    # Build FAISS index
    vector_store = VectorStore(embeddings.shape[1])
    vector_store.add_embeddings(embeddings)

    indexing_time = time.perf_counter() - indexing_start

    # Calculate raw FAISS vector storage size
    index_size_kb = (
        vector_store.total_vectors()
        * embeddings.shape[1]
        * 4
    ) / 1024

    print("Embedding dimensions:", embeddings.shape[1])
    print("Index size:", round(index_size_kb, 2), "KB")
    print("Indexing time:", round(indexing_time, 4), "seconds")

    # --------------------------------------------------
    # 5. Evaluate every query
    # --------------------------------------------------

    total_recall = 0
    search_times = []

    for item in queries:

        query = item["query"]
        relevant_ids = set(item["relevant_doc_ids"])

        # Generate query embedding
        query_embedding = generate_embeddings([query], model)

        # Measure search latency only
        search_start = time.perf_counter()

        scores, indices = vector_store.search(
            query_embedding,
            top_k=5
        )

        search_latency = (
            time.perf_counter() - search_start
        ) * 1000

        search_times.append(search_latency)

        # Get retrieved document IDs
        retrieved_ids = {
            documents[idx]["id"]
            for idx in indices[0]
            if idx != -1
        }

        # Calculate Recall@5
        relevant_retrieved = relevant_ids.intersection(
            retrieved_ids
        )

        recall = (
            len(relevant_retrieved) / len(relevant_ids)
        )

        total_recall += recall

        print("\nQuery:", query)
        print("Relevant document IDs:", relevant_ids)
        print("Retrieved document IDs:", retrieved_ids)
        print("Recall@5:", round(recall, 4))
        print("Search latency:", round(search_latency, 4), "ms")

    # --------------------------------------------------
    # 6. Calculate average metrics
    # --------------------------------------------------

    average_recall = total_recall / len(queries)

    average_search_latency = (
        sum(search_times) / len(search_times)
    )

    print("\nAverage Recall@5:", round(average_recall, 4))
    print(
        "Average Recall@5 (%):",
        round(average_recall * 100, 2),
        "%"
    )

    print(
        "Average Search Latency:",
        round(average_search_latency, 4),
        "ms"
    )

    # --------------------------------------------------
    # 7. Store model results
    # --------------------------------------------------

    benchmark_results.append({

        "Model": model_name,

        "Embedding_Dimensions": embeddings.shape[1],

        "Index_Size_KB": round(index_size_kb, 4),

        "Indexing_Time_Seconds": round(indexing_time, 4),

        "Search_Latency_ms": round(
            average_search_latency, 4
        ),

        "Recall_at_5": round(average_recall, 4)

    })


# --------------------------------------------------
# 8. Automatically save results to CSV
# --------------------------------------------------

save_results(benchmark_results)

print("\n" + "=" * 65)
print("BENCHMARK COMPLETED SUCCESSFULLY!")
print("=" * 65)
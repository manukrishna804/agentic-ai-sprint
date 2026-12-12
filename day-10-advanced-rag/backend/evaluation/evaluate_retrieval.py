import json
import time
from pathlib import Path

from app.retrieval.vector_store import search_documents
from app.retrieval.bm25_retriever import search_bm25
from app.retrieval.hybrid_search import reciprocal_rank_fusion
from app.retrieval.reranker import (
    rerank_documents,
    get_reranker
)


DATASET_PATH = Path(__file__).parent / "evaluation_dataset.json"


def calculate_metrics(results, relevant_pages, k=4):
    """
    Calculate Recall@K, Precision@K and Reciprocal Rank.

    Page-level relevance is used for this initial evaluation.
    """

    retrieved_pages = [
        chunk["metadata"]["page_number"]
        for chunk in results[:k]
    ]

    relevant_retrieved = [
        page for page in retrieved_pages
        if page in relevant_pages
    ]

    recall = (
        len(set(relevant_retrieved)) / len(relevant_pages)
        if relevant_pages else 0
    )

    precision = (
        len(relevant_retrieved) / len(retrieved_pages)
        if retrieved_pages else 0
    )

    reciprocal_rank = 0

    for rank, page in enumerate(retrieved_pages, start=1):

        if page in relevant_pages:
            reciprocal_rank = 1 / rank
            break

    return {
        "recall_at_k": recall,
        "precision_at_k": precision,
        "reciprocal_rank": reciprocal_rank
    }


def print_debug_results(
    question,
    vector_results,
    fused_results,
    reranked_results,
    k
):
    """
    Print detailed retrieval results for debugging.
    """

    print("\n" + "=" * 70)
    print("RERANKING DEBUG")
    print("=" * 70)

    print("\nQUESTION:", question)

    # Vector Search
    print("\n--- VECTOR SEARCH RESULTS ---")

    for rank, chunk in enumerate(vector_results, start=1):

        print(f"\nRank: {rank}")
        print("Page:", chunk["metadata"]["page_number"])
        print("Chunk ID:", chunk["metadata"]["chunk_id"])
        print("Content:", chunk["content"][:300])

    # RRF
    print("\n--- RRF RESULTS ---")

    for rank, chunk in enumerate(fused_results[:k], start=1):

        print(f"\nRank: {rank}")
        print("Page:", chunk["metadata"]["page_number"])
        print("Chunk ID:", chunk["metadata"]["chunk_id"])
        print("RRF Score:", chunk["rrf_score"])
        print("Content:", chunk["content"][:300])

    # Cross-Encoder
    print("\n--- CROSS-ENCODER RESULTS ---")

    for rank, chunk in enumerate(reranked_results, start=1):

        print(f"\nRank: {rank}")
        print("Page:", chunk["metadata"]["page_number"])
        print("Chunk ID:", chunk["metadata"]["chunk_id"])
        print("Rerank Score:", chunk["rerank_score"])
        print("Content:", chunk["content"][:300])

    print("\n" + "=" * 70)


def evaluate_retrieval(
    document_id: str,
    k: int = 4,
    debug_question_id: int = 8
):
    """
    Compare three retrieval approaches:

    A. Vector Search
    B. Vector Search + BM25 + RRF
    C. Vector Search + BM25 + RRF + Cross-Encoder
    """

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    # Load model before measuring individual query latency.
    get_reranker()

    experiments = {
        "vector_only": [],
        "hybrid_rrf": [],
        "hybrid_reranked": []
    }

    print("\nStarting Retrieval Evaluation...")
    print(f"Evaluation questions: {len(dataset)}")
    print(f"Top K: {k}")

    for item in dataset:

        question = item["question"]
        relevant_pages = item["relevant_pages"]

        print(f"\nEvaluating: {question}")

        # =====================================
        # EXPERIMENT A: VECTOR SEARCH
        # =====================================

        start = time.perf_counter()

        vector_results = search_documents(
            question=question,
            document_id=document_id,
            k=k
        )

        vector_latency = (
            time.perf_counter() - start
        ) * 1000

        vector_metrics = calculate_metrics(
            vector_results,
            relevant_pages,
            k
        )

        # =====================================
        # EXPERIMENT B: HYBRID SEARCH + RRF
        # =====================================

        start = time.perf_counter()

        vector_candidates = search_documents(
            question=question,
            document_id=document_id,
            k=k * 3
        )

        bm25_candidates = search_bm25(
            question=question,
            document_id=document_id,
            k=k * 3
        )

        fused_results = reciprocal_rank_fusion(
            [
                vector_candidates,
                bm25_candidates
            ]
        )

        fusion_latency = (
            time.perf_counter() - start
        ) * 1000

        hybrid_results = fused_results[:k]

        hybrid_metrics = calculate_metrics(
            hybrid_results,
            relevant_pages,
            k
        )

        # =====================================
        # EXPERIMENT C: CROSS-ENCODER RERANKING
        # =====================================

        start = time.perf_counter()

        reranked_results = rerank_documents(
            question=question,
            retrieved_chunks=fused_results,
            top_k=k
        )

        rerank_latency = (
            time.perf_counter() - start
        ) * 1000

        reranked_metrics = calculate_metrics(
            reranked_results,
            relevant_pages,
            k
        )

        # =====================================
        # DEBUG QUESTION 8
        # =====================================

        if item.get("id") == debug_question_id:

            print_debug_results(
                question=question,
                vector_results=vector_results,
                fused_results=fused_results,
                reranked_results=reranked_results,
                k=k
            )

        # =====================================
        # STORE RESULTS
        # =====================================

        experiments["vector_only"].append({
            **vector_metrics,
            "latency_ms": round(vector_latency, 2)
        })

        experiments["hybrid_rrf"].append({
            **hybrid_metrics,
            "latency_ms": round(fusion_latency, 2)
        })

        experiments["hybrid_reranked"].append({
            **reranked_metrics,
            "latency_ms": round(
                fusion_latency + rerank_latency, 2
            ),
            "fusion_latency_ms": round(fusion_latency, 2),
            "rerank_latency_ms": round(rerank_latency, 2)
        })

    # =====================================
    # CALCULATE AVERAGE METRICS
    # =====================================

    summary = {}

    for experiment, results in experiments.items():

        count = len(results)

        if count == 0:
            continue

        summary[experiment] = {

            "recall_at_k": round(
                sum(r["recall_at_k"] for r in results) / count,
                4
            ),

            "precision_at_k": round(
                sum(r["precision_at_k"] for r in results) / count,
                4
            ),

            "mrr": round(
                sum(r["reciprocal_rank"] for r in results) / count,
                4
            ),

            "average_latency_ms": round(
                sum(r["latency_ms"] for r in results) / count,
                2
            )
        }

        if experiment == "hybrid_reranked":

            summary[experiment]["average_fusion_latency_ms"] = round(
                sum(r["fusion_latency_ms"] for r in results) / count,
                2
            )

            summary[experiment]["average_rerank_latency_ms"] = round(
                sum(r["rerank_latency_ms"] for r in results) / count,
                2
            )

    return {
        "total_questions": len(dataset),
        "k": k,
        "summary": summary,
        "individual_results": experiments
    }
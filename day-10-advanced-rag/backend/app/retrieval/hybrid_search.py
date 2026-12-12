from app.retrieval.vector_store import search_documents
from app.retrieval.bm25_retriever import search_bm25
from app.retrieval.reranker import rerank_documents


def reciprocal_rank_fusion(
    result_lists,
    k: int = 60
):
    """
    Combine multiple ranked result lists using RRF.
    """

    fused_scores = {}
    chunk_data = {}

    for results in result_lists:

        for rank, chunk in enumerate(results, start=1):

            chunk_id = chunk["metadata"]["chunk_id"]

            score = 1 / (k + rank)

            fused_scores[chunk_id] = (
                fused_scores.get(chunk_id, 0) + score
            )

            chunk_data[chunk_id] = chunk

    ranked_chunks = sorted(
        fused_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    final_results = []

    for chunk_id, score in ranked_chunks:

        chunk = chunk_data[chunk_id].copy()

        chunk["rrf_score"] = score

        final_results.append(chunk)

    return final_results


def hybrid_search(
    question: str,
    document_id: str,
    k: int = 4
):
    """
    Perform hybrid retrieval using:
    1. Vector Search
    2. BM25 Search
    3. Reciprocal Rank Fusion
    4. Cross-Encoder Reranking
    """

    # 1. Vector Search
    vector_results = search_documents(
        question=question,
        document_id=document_id,
        k=k * 3
    )

    # 2. BM25 Search
    bm25_results = search_bm25(
        question=question,
        document_id=document_id,
        k=k * 3
    )

    # 3. Reciprocal Rank Fusion
    fused_results = reciprocal_rank_fusion(
        result_lists=[
            vector_results,
            bm25_results
        ]
    )

    # 4. Cross-Encoder Reranking
    reranked_results = rerank_documents(
        question=question,
        retrieved_chunks=fused_results,
        top_k=k
    )

    return reranked_results
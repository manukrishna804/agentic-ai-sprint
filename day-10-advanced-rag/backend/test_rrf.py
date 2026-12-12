from app.retrieval.hybrid_search import reciprocal_rank_fusion


vector_results = [
    {
        "content": "Python is used in AI.",
        "metadata": {"chunk_id": "chunk_1"},
        "distance": 0.2
    },
    {
        "content": "Machine learning uses algorithms.",
        "metadata": {"chunk_id": "chunk_2"},
        "distance": 0.4
    }
]


bm25_results = [
    {
        "content": "Machine learning uses algorithms.",
        "metadata": {"chunk_id": "chunk_2"},
        "bm25_score": 2.5
    },
    {
        "content": "Python is used in AI.",
        "metadata": {"chunk_id": "chunk_1"},
        "bm25_score": 1.8
    }
]


results = reciprocal_rank_fusion(
    [vector_results, bm25_results]
)


print("\nRRF Results:")

for result in results:
    print(
        result["metadata"]["chunk_id"],
        "->",
        result["rrf_score"]
    )
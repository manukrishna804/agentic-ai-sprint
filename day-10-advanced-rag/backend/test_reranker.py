from app.retrieval.reranker import rerank_documents


question = "What is machine learning?"


chunks = [
    {
        "content": "Python is a popular programming language.",
        "metadata": {"chunk_id": "chunk_1", "page_number": 1}
    },
    {
        "content": "Machine learning enables computers to learn patterns from data.",
        "metadata": {"chunk_id": "chunk_2", "page_number": 2}
    },
    {
        "content": "React is a JavaScript library for building interfaces.",
        "metadata": {"chunk_id": "chunk_3", "page_number": 3}
    },
    {
        "content": "Supervised learning uses labelled training data.",
        "metadata": {"chunk_id": "chunk_4", "page_number": 4}
    }
]


results = rerank_documents(
    question=question,
    retrieved_chunks=chunks,
    top_k=3
)


print("\nReranked Results:")

for result in results:
    print("\nChunk:", result["metadata"]["chunk_id"])
    print("Content:", result["content"])
    print("Score:", result["rerank_score"])
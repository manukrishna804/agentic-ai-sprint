from app.retrieval.query_rewriter import rewrite_query


chat_history = [
    {
        "role": "user",
        "content": "What is machine learning?"
    },
    {
        "role": "assistant",
        "content": "Machine learning enables computers to learn patterns from data."
    }
]


question = "What are its types?"


rewritten_query = rewrite_query(
    question=question,
    chat_history=chat_history
)


print("\nOriginal Question:")
print(question)

print("\nRewritten Query:")
print(rewritten_query)
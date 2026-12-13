from classifier import classify_intent


queries = [
    "Hello, how are you?",
    "Explain machine learning",
    "Summarize my uploaded PDF",
    "Find information about embeddings in my document",
    "Calculate 250 * 40",
    "What is 25 percent of 800?"
]


for query in queries:

    result = classify_intent(query)

    print("\nUser Query:", query)
    print("Intent:", result.intent)
    print("Confidence:", result.confidence)
    print("Reason:", result.reason)

    print("-" * 50)
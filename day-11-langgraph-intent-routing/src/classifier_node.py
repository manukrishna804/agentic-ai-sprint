from classifier import classify_intent


def classifier_node(state):

    print("\n[CLASSIFIER NODE]")

    query = state["query"]

    result = classify_intent(query)

    print("Detected Intent:", result.intent)
    print("Confidence:", result.confidence)

    return {
        "intent": result.intent,
        "confidence": result.confidence,
        "reason": result.reason
    }
def route_query(state):

    intent = state["intent"]

    print("\n[ROUTER]")
    print("Detected Intent:", intent)

    if intent == "chat":
        return "chat"

    elif intent == "rag":
        return "rag"

    elif intent == "tools":
        return "tools"

    else:
        return "chat"
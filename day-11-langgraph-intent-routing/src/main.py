from graph import app


def run_agent(query):

    initial_state = {
        "query": query,
        "intent": "",
        "confidence": 0.0,
        "reason": "",
        "response": ""
    }

    result = app.invoke(initial_state)

    print("\n========== FINAL RESULT ==========")

    print("Query:", result["query"])

    print("Intent:", result["intent"])

    print("Response:", result["response"])

    print("==================================")


if __name__ == "__main__":

    print("========== SMARTROUTE AI ==========")

    while True:

        query = input("\nEnter your query (exit to stop): ")

        if query.lower() == "exit":
            break

        run_agent(query)
from src.graphrag_engine import ask_graphrag, retrieve_graph_context

questions = [
    "Who founded SpaceX?",
    "Which rocket did SpaceX develop?",
    "What technology does Falcon 9 use?",
    "Where is SpaceX headquartered?"
]

for question in questions:

    print("\n" + "=" * 60)
    print("QUESTION:", question)

    context = retrieve_graph_context(question)

    print("\nRETRIEVED CONTEXT:")
    print(context)

    answer = ask_graphrag(question)

    print("\nGENERATED ANSWER:")
    print(answer)
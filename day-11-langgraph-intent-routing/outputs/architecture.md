                  USER QUERY
                      |
                      v
               CLASSIFIER NODE
                      |
                      v
                INTENT ROUTER
                      |
             Conditional Edges
              /       |       \
             /        |        \
            v         v         v
        CHAT NODE   RAG NODE  TOOLS NODE
            |         |         |
            v         v         v
        LLM Reply  Retrieval  Calculator
            |       + LLM       |
            |         |         |
            v         v         v
                 FINAL RESPONSE

- Classifier: Identifies whether the query is chat, RAG, or tools.
- Router: Uses conditional edges to select the appropriate node.
- Chat Node: Handles general conversational queries.
- RAG Node: Retrieves relevant knowledge and generates grounded responses.
- Tools Node: Extracts mathematical expressions and executes calculations.
- Token Tracker: Records API token usage for each component.
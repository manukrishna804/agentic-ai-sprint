import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from utils.token_tracker import record_usage
from utils.retriever import (
    load_documents,
    create_vector_index,
    retrieve_documents
)

load_dotenv()

# Initialize LLM
llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
    temperature=0.3
)

# Build vector index
documents = load_documents()
vector_index = create_vector_index(documents)


def rag_node(state):

    print("\n[RAG NODE EXECUTED]")

    query = state["query"]

    # Retrieve relevant documents
    results = retrieve_documents(
        query,
        vector_index,
        documents,
        top_k=3
    )

    context = "\n\n".join(
        result["document"] for result in results
    )

    print("\n[RETRIEVED CONTEXT]")
    print(context)

    # Generate grounded answer
    prompt = f"""
    Answer the user's question using the provided context.

    If the answer is not available in the context,
    clearly mention that the knowledge base does not contain
    sufficient information.

    Context:
    {context}

    User Question:
    {query}
    """

    response = llm.invoke(prompt)
    usage = response.usage_metadata
    record_usage("rag", usage)

    return {
        "response": response.content
    }
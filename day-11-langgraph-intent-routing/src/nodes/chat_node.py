import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


# Initialize LLM
llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
    temperature=0.7
)


def chat_node(state):

    print("\n[CHAT NODE EXECUTED]")

    query = state["query"]

    # Generate response
    response = llm.invoke(query)

    return {
        "response": response.content
    }
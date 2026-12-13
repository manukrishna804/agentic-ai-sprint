import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from utils.token_tracker import record_usage

load_dotenv()

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
    temperature=0.7
)


def chat_node(state):

    print("\n[CHAT NODE EXECUTED]")

    query = state["query"]

    response = llm.invoke(query)

    # Track actual token usage
    usage = response.usage_metadata

    record_usage("chat", usage)

    return {
        "response": response.content
    }
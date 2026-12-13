
import os

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import Literal

from langchain_groq import ChatGroq


# Load environment variables
load_dotenv()


# Define structured output
class IntentResult(BaseModel):

    intent: Literal["chat", "rag", "tools"] = Field(
        description="Detected intent: chat, rag, or tools"
    )

    confidence: float = Field(
        ge=0,
        le=1,
        description="Confidence score between 0 and 1"
    )

    reason: str = Field(
        description="Short explanation for the classification"
    )


# Initialize Groq LLM
llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
    temperature=0
)


# Enable structured output
structured_llm = llm.with_structured_output(IntentResult)


# Intent classification function
def classify_intent(query: str):

    prompt = f"""
    You are an intelligent intent classification assistant
    for an AI application called SmartRoute AI.

    Your task is to classify the user's query into EXACTLY
    ONE of these three categories.

    CATEGORY 1: CHAT

    Choose "chat" when the user asks:
    - Greetings and casual conversations.
    - General knowledge questions.
    - Conceptual explanations.
    - Questions answerable using general LLM knowledge.
    - General educational questions.

    Examples:
    "Hello, how are you?" -> chat
    "Explain the difference between AI and ML." -> chat
    "What is Python?" -> chat
    "Explain supervised learning." -> chat


    CATEGORY 2: RAG

    Choose "rag" when the user explicitly needs information
    retrieved from the application's external knowledge base,
    uploaded documents, PDFs, or stored information.

    Important:
    Questions about the application's knowledge base must
    be classified as RAG even if they look like general
    knowledge questions.

    Examples:
    "What does our knowledge base say about RAG?" -> rag
    "Search the knowledge base for LangGraph." -> rag
    "Summarize my uploaded PDF." -> rag
    "Find information about AI in my documents." -> rag
    "According to the stored documents, what is deep learning?" -> rag


    CATEGORY 3: TOOLS

    Choose "tools" when the user requests an operation
    that requires executing a tool.

    Examples:
    "Calculate 500 * 25." -> tools
    "What is 25 percent of 800?" -> tools
    "Calculate the square root of 144." -> tools
    "Convert 100 kilometers into meters." -> tools


    CLASSIFICATION RULES:

    1. Do not classify every educational question as RAG.
    2. General knowledge questions belong to CHAT.
    3. Questions explicitly asking to search, retrieve,
       summarize, or use stored documents belong to RAG.
    4. Mathematical and executable operations belong to TOOLS.
    5. Return exactly one intent.
    6. Provide a confidence score between 0 and 1.
    7. Keep the reason short and clear.


    USER QUERY:
    {query}
    """

    result = structured_llm.invoke(prompt)

    return result


import os
import json

from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError
from typing import Literal

from langchain_groq import ChatGroq
from utils.token_tracker import record_usage


# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()


# ==========================================
# STRUCTURED OUTPUT SCHEMA
# ==========================================

class IntentResult(BaseModel):

    intent: Literal["chat", "rag", "tools"] = Field(
        description="Detected intent: chat, rag, or tools"
    )

    confidence: float = Field(
        default=0.5,
        ge=0,
        le=1,
        description="Confidence score between 0 and 1"
    )

    reason: str = Field(
        default="No explanation provided by the classifier.",
        description="Short explanation for the classification"
    )


# ==========================================
# INITIALIZE GROQ LLM
# ==========================================

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
    temperature=0
)


# ==========================================
# ENABLE STRUCTURED OUTPUT
# ==========================================

structured_llm = llm.with_structured_output(
    IntentResult,
    method="json_mode",
    include_raw=True
)


# ==========================================
# INTENT CLASSIFICATION
# ==========================================

def classify_intent(query: str) -> IntentResult:

    prompt = f"""
    You are an intelligent intent classification assistant
    for SmartRoute AI.

    Classify the user query into exactly ONE category.

    CHAT:
    - General conversation
    - Greetings
    - General knowledge questions
    - Concept explanations

    RAG:
    - Requests to search uploaded documents
    - Questions about PDFs
    - Requests to retrieve information from a knowledge base
    - Questions referring to stored information

    TOOLS:
    - Mathematical calculations
    - Arithmetic operations
    - Executable operations

    EXAMPLES:

    Hello, how are you? -> chat
    Explain AI vs ML -> chat
    What is RAG? -> chat
    What does our knowledge base say about RAG? -> rag
    Summarize my uploaded PDF -> rag
    Calculate 500 * 25 -> tools
    What is 25 percent of 800? -> tools

    IMPORTANT:
    - Intent must be lowercase.
    - Allowed intents: chat, rag, tools.
    - Confidence must be between 0 and 1.
    - Include all three fields: intent, confidence, reason.
    - Return valid JSON only.

    USER QUERY:
    {query}
    """

    # ==========================================
    # CALL LLM
    # ==========================================

    result = structured_llm.invoke(prompt)

    raw_response = result["raw"]

    # ==========================================
    # TOKEN TRACKING
    # ==========================================

    usage = raw_response.usage_metadata
    record_usage("classifier", usage)

    prediction = result["parsed"]

    # ==========================================
    # FALLBACK JSON PARSING
    # ==========================================

    if prediction is None:

        print("\n[CLASSIFIER WARNING]")
        print("Structured output parsing failed.")
        print("Attempting fallback JSON parsing...")

        try:

            data = json.loads(raw_response.content)

            # Normalize intent
            intent = data.get("intent")

            if not isinstance(intent, str):
                raise ValueError("Missing or invalid intent")

            data["intent"] = intent.strip().lower()

            # Supply defaults for missing fields
            data.setdefault("confidence", 0.5)

            data.setdefault(
                "reason",
                "Automatically classified using fallback parsing."
            )

            # Validate using Pydantic
            prediction = IntentResult(**data)

            print("[CLASSIFIER] Fallback parsing successful.")

        except (
            json.JSONDecodeError,
            KeyError,
            TypeError,
            AttributeError,
            ValueError,
            ValidationError
        ) as error:

            print("\n[CLASSIFIER ERROR]")
            print("Raw response:", raw_response.content)
            print("Error:", error)

            raise ValueError(
                "Unable to classify the user query."
            ) from error

    return prediction

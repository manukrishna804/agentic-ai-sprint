import os
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SIMPLE_MODEL = "openai/gpt-oss-20b"
COMPLEX_MODEL = "openai/gpt-oss-120b"


def classify_complexity(question):

    keywords = [
        "compare",
        "analyze",
        "design",
        "architecture",
        "implement",
        "debug",
        "optimize",
        "explain in detail"
    ]

    question_lower = question.lower()

    if any(word in question_lower for word in keywords):
        return "complex"

    return "simple"


def select_model(question):

    complexity = classify_complexity(question)

    if complexity == "complex":
        return COMPLEX_MODEL, complexity

    return SIMPLE_MODEL, complexity


def routed_llm_call(question):

    model, complexity = select_model(question)

    start = time.perf_counter()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.3,
        max_tokens=500
    )

    latency = time.perf_counter() - start

    return {
        "question": question,
        "complexity": complexity,
        "selected_model": model,
        "answer": response.choices[0].message.content,
        "input_tokens": response.usage.prompt_tokens,
        "output_tokens": response.usage.completion_tokens,
        "latency": round(latency, 4)
    }


if __name__ == "__main__":

    questions = [
        "What is an AI agent?",
        "Compare RAG and traditional LLM systems.",
        "Design an Agentic AI architecture.",
        "What is prompt caching?"
    ]

    for question in questions:

        print("\nProcessing:", question)

        result = routed_llm_call(question)

        print("Complexity:", result["complexity"])
        print("Selected Model:", result["selected_model"])
        print("Input Tokens:", result["input_tokens"])
        print("Output Tokens:", result["output_tokens"])
        print("Latency:", result["latency"], "seconds")
        print("Answer:", result["answer"][:250], "...")
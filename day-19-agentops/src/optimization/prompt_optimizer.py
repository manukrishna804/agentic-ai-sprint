import os
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")


BASELINE_PROMPT = """
You are a highly knowledgeable and helpful AI assistant.

Your task is to answer the user's question accurately and clearly.
Provide a detailed explanation with relevant information.
Make sure your answer is complete, informative and easy to understand.
Avoid incorrect or misleading information.

User Question:
{question}
"""


OPTIMIZED_PROMPT = """
Answer the question accurately and clearly.
Keep the response concise and include only relevant information.

Question:
{question}
"""


def generate_response(question, prompt_type="baseline"):

    if prompt_type == "baseline":
        prompt = BASELINE_PROMPT.format(question=question)
    else:
        prompt = OPTIMIZED_PROMPT.format(question=question)

    start_time = time.perf_counter()

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0,
        max_tokens=500
    )

    latency = time.perf_counter() - start_time

    answer = response.choices[0].message.content

    return {
        "prompt_type": prompt_type,
        "answer": answer,
        "input_tokens": response.usage.prompt_tokens,
        "output_tokens": response.usage.completion_tokens,
        "total_tokens": response.usage.total_tokens,
        "latency": round(latency, 4)
    }


if __name__ == "__main__":

    question = "Explain how an AI agent works."

    baseline = generate_response(question, "baseline")
    optimized = generate_response(question, "optimized")

    print("\n========== BASELINE ==========")
    print(baseline)

    print("\n========== OPTIMIZED ==========")
    print(optimized)
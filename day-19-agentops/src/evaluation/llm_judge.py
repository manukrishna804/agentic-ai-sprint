import os
import json

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = os.getenv("GROQ_MODEL")


def evaluate_answer(question, expected_answer, generated_answer):

    prompt = f"""
You are an AI response evaluator.

Evaluate the generated answer against the expected answer.

Question:
{question}

Expected Answer:
{expected_answer}

Generated Answer:
{generated_answer}

Evaluate using these criteria:

1. Correctness: Is the answer factually correct?
2. Relevance: Does it answer the question?
3. Completeness: Does it cover the important information?

Give each criterion a score between 1 and 5.

Return ONLY valid JSON in this format:

{{
    "correctness": 1,
    "relevance": 1,
    "completeness": 1,
    "overall_score": 1,
    "reason": "Brief explanation"
}}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    result = response.choices[0].message.content

    # Parse JSON response
    result = json.loads(result)

    return result
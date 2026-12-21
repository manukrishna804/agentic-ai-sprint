import os
import json
import pandas as pd
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field

from src.evaluation.dataset import evaluation_dataset
from src.optimization.prompt_optimizer import generate_response

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")
class QualityScore(BaseModel):
    correctness: int = Field(ge=1, le=5)
    relevance: int = Field(ge=1, le=5)
    completeness: int = Field(ge=1, le=5)
    overall_score: float = Field(ge=1, le=5)
    reason: str

def evaluate_quality(question, expected, generated):

    prompt = f"""
Evaluate the generated answer against the expected answer.

Question: {question}

Expected answer:
{expected}

Generated answer:
{generated}

Give scores from 1 to 5 for:
- correctness
- relevance
- completeness

Calculate overall_score as their average.
Give a short reason.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are an impartial AI evaluator."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        max_completion_tokens=500,
        reasoning_effort="low",
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "quality_evaluation",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "correctness": {"type": "integer"},
                        "relevance": {"type": "integer"},
                        "completeness": {"type": "integer"},
                        "overall_score": {"type": "number"},
                        "reason": {"type": "string"}
                    },
                    "required": [
                        "correctness",
                        "relevance",
                        "completeness",
                        "overall_score",
                        "reason"
                    ],
                    "additionalProperties": False
                }
            }
        }
    )

    result = response.choices[0].message.content

    if not result:
        raise ValueError("Empty evaluator response")

    return json.loads(result)
def run_quality_benchmark():

    results = []

    for index, item in enumerate(evaluation_dataset[:2], start=1):

        question = item["question"]
        expected = item["expected_answer"]

        print(f"\nEvaluating {index}/5: {question}")

        baseline = generate_response(question, "baseline")
        optimized = generate_response(question, "optimized")

        baseline_score = evaluate_quality(
            question, expected, baseline["answer"]
        )

        optimized_score = evaluate_quality(
            question, expected, optimized["answer"]
        )

        results.append({
            "question": question,
            "baseline_quality": baseline_score["overall_score"],
            "optimized_quality": optimized_score["overall_score"],
            "baseline_reason": baseline_score["reason"],
            "optimized_reason": optimized_score["reason"]
        })

    df = pd.DataFrame(results)

    os.makedirs("outputs", exist_ok=True)

    df.to_csv("outputs/quality_benchmark.csv", index=False)

    print("\n========== QUALITY COMPARISON ==========")
    print(df.to_string(index=False))

    print("\nAverage baseline quality:",
          round(df["baseline_quality"].mean(), 2))

    print("Average optimized quality:",
          round(df["optimized_quality"].mean(), 2))

    print("\nSaved to outputs/quality_benchmark.csv")


if __name__ == "__main__":
    run_quality_benchmark()
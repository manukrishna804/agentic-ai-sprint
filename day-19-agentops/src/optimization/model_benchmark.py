import os
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODELS = [
    "openai/gpt-oss-20b",
    "openai/gpt-oss-120b"
]

QUESTIONS = [
    "What is an AI agent?",
    "What is RAG?"
]


def benchmark_models():

    results = []

    for question in QUESTIONS:

        for model in MODELS:

            print(f"\nTesting {model}: {question}")

            result = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "user", "content": question}
                ],
                temperature=0,
                max_tokens=200
            )

            results.append({
                "question": question,
                "model": model,
                "input_tokens": result.usage.prompt_tokens,
                "output_tokens": result.usage.completion_tokens,
                "latency": round(
                    result.usage.completion_time
                    if result.usage.completion_time
                    else 0,
                    4
                )
            })

    df = pd.DataFrame(results)

    os.makedirs("outputs", exist_ok=True)

    df.to_csv(
        "outputs/model_benchmark.csv",
        index=False
    )

    print("\n========== MODEL BENCHMARK ==========")
    print(df.to_string(index=False))

    print("\n========== MODEL SUMMARY ==========")

    print(
        df.groupby("model")[
            ["input_tokens", "output_tokens", "latency"]
        ].mean()
    )

    print("\nSaved to outputs/model_benchmark.csv")


if __name__ == "__main__":
    benchmark_models()
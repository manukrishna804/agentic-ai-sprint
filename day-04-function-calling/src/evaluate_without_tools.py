import os
import time
import csv
from datetime import datetime
from pathlib import Path

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-20b"

RESULTS_FILE = (
    Path(__file__).resolve().parent.parent
    / "evaluation"
    / "results.csv"
)


def get_user_prompt():
    print("\n========== ENTER YOUR PROMPT ==========")
    print("Enter your prompt below.")
    print("Type END on a new line when finished.")
    print("=======================================\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    return "\n".join(lines)


def save_results(data):
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    file_exists = RESULTS_FILE.exists()

    fieldnames = [
        "timestamp",
        "experiment",
        "model",
        "status",
        "latency",
        "input_tokens",
        "output_tokens",
        "total_tokens",
        "api_calls",
        "tool_executions",
        "finish_reason"
    ]

    with open(RESULTS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists or RESULTS_FILE.stat().st_size == 0:
            writer.writeheader()

        writer.writerow(data)

    print("\nResults saved to:", RESULTS_FILE)


def evaluate_without_tools():

    user_prompt = get_user_prompt()

    if not user_prompt.strip():
        print("Prompt cannot be empty.")
        return

    messages = [
        {
            "role": "system",
            "content": (
                "You are an accurate financial analysis assistant. "
                "Complete all requested calculations and provide "
                "a structured report."
            )
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    print("\nStarting evaluation WITHOUT function calling...")

    start_time = time.perf_counter()

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )

    latency = time.perf_counter() - start_time

    answer = response.choices[0].message.content
    usage = response.usage
    finish_reason = response.choices[0].finish_reason

    input_tokens = usage.prompt_tokens
    output_tokens = usage.completion_tokens
    total_tokens = usage.total_tokens

    print("\n========== AI RESPONSE ==========")
    print(answer)

    print("\n========== EVALUATION METRICS ==========")
    print("Experiment: Without Function Calling")
    print("Model:", MODEL)
    print("API Calls: 1")
    print("Tool Executions: 0")
    print("Latency:", round(latency, 4), "seconds")
    print("Input Tokens:", input_tokens)
    print("Output Tokens:", output_tokens)
    print("Total Tokens:", total_tokens)

    result = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "experiment": "Without Function Calling",
        "model": MODEL,
        "status": "Success" if answer else "Failed",
        "latency": round(latency, 4),
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
        "api_calls": 1,
        "tool_executions": 0,
        "finish_reason": finish_reason
    }

    save_results(result)


if __name__ == "__main__":
    evaluate_without_tools()
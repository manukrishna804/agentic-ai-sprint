import os
import time
import json
import csv

from datetime import datetime
from pathlib import Path

from groq import Groq, BadRequestError
from dotenv import load_dotenv

from tools import tools
from calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    modulus
)

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-20b"

MAX_ITERATIONS = 20
MAX_RETRIES = 3

RESULTS_FILE = (
    Path(__file__).resolve().parent.parent
    / "evaluation"
    / "results.csv"
)

available_functions = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "power": power,
    "modulus": modulus
}


# --------------------------------------------------
# USER PROMPT INPUT
# --------------------------------------------------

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


# --------------------------------------------------
# GROQ API WITH RETRY
# --------------------------------------------------

def create_completion_with_retry(messages, metrics):

    for attempt in range(MAX_RETRIES):

        metrics["api_calls"] += 1

        try:

            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                tools=tools,
                tool_choice="auto"
            )

            metrics["input_tokens"] += response.usage.prompt_tokens
            metrics["output_tokens"] += response.usage.completion_tokens

            return response

        except BadRequestError as error:

            error_message = str(error)

            if (
                "tool_use_failed" in error_message
                and attempt < MAX_RETRIES - 1
            ):

                print(
                    f"\nInvalid tool call generated. "
                    f"Retrying ({attempt + 1}/{MAX_RETRIES - 1})..."
                )

                time.sleep(1)

                continue

            raise


# --------------------------------------------------
# CSV RESULT STORAGE
# --------------------------------------------------

def save_results(data):

    RESULTS_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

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

    file_exists = RESULTS_FILE.exists()

    with open(
        RESULTS_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        if not file_exists or RESULTS_FILE.stat().st_size == 0:
            writer.writeheader()

        writer.writerow(data)

    print("\nResults saved to:", RESULTS_FILE)


# --------------------------------------------------
# MULTI-STEP FUNCTION CALLING
# --------------------------------------------------

def evaluate_with_tools():

    user_prompt = get_user_prompt()

    if not user_prompt.strip():

        print("Prompt cannot be empty.")
        return

    messages = [
        {
            "role": "system",
            "content": (
                "You are an accurate financial analysis assistant. "
                "Use calculator tools for every mathematical operation. "
                "Perform complex calculations step by step. "
                "Use previous tool results in subsequent calculations. "
                "Never invent numerical results. "
                "Provide a complete report after finishing."
            )
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    metrics = {
        "api_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "tool_executions": 0
    }

    answer = None
    finish_reason = None
    status = "Failed"

    print(
        "\nStarting evaluation WITH multi-step function calling..."
    )

    start_time = time.perf_counter()

    try:

        for iteration in range(MAX_ITERATIONS):

            response = create_completion_with_retry(
                messages,
                metrics
            )

            response_message = response.choices[0].message

            finish_reason = response.choices[0].finish_reason

            messages.append(response_message)

            # Check whether the model has finished.

            if not response_message.tool_calls:

                answer = response_message.content

                if answer:
                    status = "Success"

                break

            # Execute requested tools.

            for tool_call in response_message.tool_calls:

                function_name = tool_call.function.name

                arguments = json.loads(
                    tool_call.function.arguments
                )

                print("\nSelected Tool:", function_name)
                print("Arguments:", arguments)

                if function_name not in available_functions:

                    raise ValueError(
                        f"Unknown function: {function_name}"
                    )

                function_to_call = available_functions[
                    function_name
                ]

                result = function_to_call(**arguments)

                metrics["tool_executions"] += 1

                print("Tool Result:", result)

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result)
                })

        else:

            raise RuntimeError(
                "Maximum iterations reached without final response."
            )

    except Exception as error:

        print("\nEvaluation failed:", error)

        status = "Failed"

    latency = time.perf_counter() - start_time

    # --------------------------------------------------
    # DISPLAY RESULTS
    # --------------------------------------------------

    print("\n========== AI RESPONSE ==========")

    print(
        answer if answer else "No final response generated."
    )

    total_tokens = (
        metrics["input_tokens"]
        + metrics["output_tokens"]
    )

    print("\n========== EVALUATION METRICS ==========")

    print("Experiment: Multi-step Function Calling")
    print("Model:", MODEL)
    print("Status:", status)
    print("API Calls:", metrics["api_calls"])
    print("Tool Executions:", metrics["tool_executions"])
    print("Latency:", round(latency, 4), "seconds")
    print("Input Tokens:", metrics["input_tokens"])
    print("Output Tokens:", metrics["output_tokens"])
    print("Total Tokens:", total_tokens)

    # --------------------------------------------------
    # SAVE EVALUATION RESULTS
    # --------------------------------------------------

    result = {

        "timestamp": datetime.now().isoformat(
            timespec="seconds"
        ),

        "experiment": "With Multi-step Function Calling",

        "model": MODEL,

        "status": status,

        "latency": round(latency, 4),

        "input_tokens": metrics["input_tokens"],

        "output_tokens": metrics["output_tokens"],

        "total_tokens": total_tokens,

        "api_calls": metrics["api_calls"],

        "tool_executions": metrics["tool_executions"],

        "finish_reason": finish_reason
    }

    save_results(result)


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":

    evaluate_with_tools()
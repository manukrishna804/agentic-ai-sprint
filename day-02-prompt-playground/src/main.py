import os
import json
import csv
from groq import Groq
from dotenv import load_dotenv

from src.prompts import get_prompt
from src.metrics import (
    start_timer,
    stop_timer,
    extract_token_usage,
    calculate_cost
)

# ==========================================
# CONFIGURATION
# ==========================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL")
input_price = float(os.getenv("INPUT_PRICE_PER_MILLION"))
output_price = float(os.getenv("OUTPUT_PRICE_PER_MILLION"))

if not api_key:
    raise ValueError("Groq API key not found!")

if not model:
    raise ValueError("Groq model not configured!")

client = Groq(api_key=api_key)


# ==========================================
# LOAD TEST QUESTIONS
# ==========================================

def load_questions():

    file_path = "data/test_prompts.json"

    with open(file_path, "r", encoding="utf-8") as file:
        questions = json.load(file)

    return questions


# ==========================================
# PROMPTING TECHNIQUES
# ==========================================

TECHNIQUES = [
    "zero_shot",
    "few_shot",
    "role",
    "reasoning"
]


# ==========================================
# CALL GROQ API
# ==========================================

def generate_response(messages):

    start_time = start_timer()

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.2
    )

    latency = stop_timer(start_time)

    answer = response.choices[0].message.content

    token_usage = extract_token_usage(response)

    return answer, latency, token_usage
def save_result(result):

    file_path = "results.csv"

    file_exists = os.path.exists(file_path)

    with open(file_path, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "question_id",
                "category",
                "technique",
                "input_tokens",
                "output_tokens",
                "total_tokens",
                "latency",
                "input_cost",
                "output_cost",
                "total_cost"
            ]
        )

        if not file_exists or os.path.getsize(file_path) == 0:
            writer.writeheader()

        writer.writerow(result)

def save_response(question_id, category, technique, question, answer):

    os.makedirs("outputs", exist_ok=True)

    with open("outputs/responses.txt", "a", encoding="utf-8") as file:

        file.write("=" * 70 + "\n")
        file.write(f"QUESTION ID: {question_id}\n")
        file.write(f"CATEGORY: {category}\n")
        file.write(f"TECHNIQUE: {technique.upper()}\n")
        file.write(f"QUESTION: {question}\n\n")

        file.write("RESPONSE:\n")
        file.write(answer + "\n\n")


# ==========================================
# RUN PROMPT PLAYGROUND
# ==========================================
# ==========================================
# RUN PROMPT PLAYGROUND
# ==========================================

def run_playground():

    os.makedirs("outputs", exist_ok=True)

    # Clear previous responses before starting a new experiment
    with open("outputs/responses.txt", "w", encoding="utf-8") as file:
        file.write("DAY 2 - PROMPT PLAYGROUND RESPONSES\n\n")

    questions = load_questions()

    total_responses = 0

    for item in questions:

        question_id = item["id"]
        category = item["category"]
        question = item["question"]

        print("\n" + "=" * 70)
        print(f"QUESTION {question_id}: {category}")
        print("=" * 70)

        print(f"\nQuestion: {question}")

        for technique in TECHNIQUES:

            print("\n" + "-" * 60)
            print(f"TECHNIQUE: {technique.upper()}")
            print("-" * 60)

            messages = get_prompt(technique, question)

            answer, latency, token_usage = generate_response(messages)

            # Save generated response
            save_response(
                question_id,
                category,
                technique,
                question,
                answer
            )

            # Calculate API cost
            cost = calculate_cost(
                token_usage["input_tokens"],
                token_usage["output_tokens"],
                input_price,
                output_price
            )

            # Prepare result
            result = {
                "question_id": question_id,
                "category": category,
                "technique": technique,
                "input_tokens": token_usage["input_tokens"],
                "output_tokens": token_usage["output_tokens"],
                "total_tokens": token_usage["total_tokens"],
                "latency": round(latency, 4),
                "input_cost": cost["input_cost"],
                "output_cost": cost["output_cost"],
                "total_cost": cost["total_cost"]
            }

            # Save metrics to CSV
            save_result(result)

            print("\nResponse:")
            print(answer)

            print("\nPerformance Metrics:")
            print(f"Latency: {latency:.4f} seconds")
            print(f"Input Tokens: {token_usage['input_tokens']}")
            print(f"Output Tokens: {token_usage['output_tokens']}")
            print(f"Total Tokens: {token_usage['total_tokens']}")
            print(f"Input Cost: ${cost['input_cost']:.8f}")
            print(f"Output Cost: ${cost['output_cost']:.8f}")
            print(f"Total Cost: ${cost['total_cost']:.8f}")

            total_responses += 1

    print("\n" + "=" * 70)
    print("PROMPT PLAYGROUND COMPLETED")
    print("=" * 70)

    print(f"Total Questions: {len(questions)}")
    print(f"Total Techniques: {len(TECHNIQUES)}")
    print(f"Total LLM Responses: {total_responses}")

# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    run_playground()
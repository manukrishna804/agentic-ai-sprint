import os
import json

from groq import Groq
from dotenv import load_dotenv

from src.prompts import get_prompt


# ==========================================
# CONFIGURATION
# ==========================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL")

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

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.2
    )

    answer = response.choices[0].message.content

    return answer


# ==========================================
# RUN PROMPT PLAYGROUND
# ==========================================

def run_playground():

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

            answer = generate_response(messages)

            print("\nResponse:")
            print(answer)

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
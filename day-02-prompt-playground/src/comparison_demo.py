
from groq import Groq
from dotenv import load_dotenv
import os

from src.prompts import get_prompt
from src.main import load_questions, TECHNIQUES

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


def run_comparison():

    questions = load_questions()

    # Select the first question
    selected_question = questions[0]
    question = selected_question["question"]

    print("\n" + "=" * 90)
    print("             DAY 02 | PROMPT ENGINEERING PLAYGROUND")
    print("=" * 90)

    print("\nQUESTION:")
    print(question)

    for technique in TECHNIQUES:

        print("\n" + "-" * 90)
        print(f"PROMPTING TECHNIQUE: {technique.upper()}")
        print("-" * 90)

        messages = get_prompt(technique, question)

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.7
        )

        answer = response.choices[0].message.content

        print("\nLLM RESPONSE:\n")
        print(answer)

        if response.usage:
            print("\nTOKEN USAGE:")
            print(f"Input Tokens  : {response.usage.prompt_tokens}")
            print(f"Output Tokens : {response.usage.completion_tokens}")
            print(f"Total Tokens  : {response.usage.total_tokens}")

    print("\n" + "=" * 90)
    print("              COMPARISON COMPLETED")
    print("=" * 90)


if __name__ == "__main__":
    run_comparison()

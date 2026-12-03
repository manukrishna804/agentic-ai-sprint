import os

from dotenv import load_dotenv
from groq import Groq


# Load environment variables
load_dotenv()


# Model configuration
MODEL = "openai/gpt-oss-20b"


def get_groq_client():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key not found!")

    client = Groq(api_key=api_key)

    return client


def generate_response(prompt):

    client = get_groq_client()

    response = client.chat.completions.create(

        model=MODEL,

        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant. "
                           "Explain technical concepts clearly."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        max_completion_tokens=512

    )

    answer = response.choices[0].message.content

    usage = response.usage

    return {
        "response": answer,
        "input_tokens": usage.prompt_tokens if usage else 0,
        "output_tokens": usage.completion_tokens if usage else 0
    }


if __name__ == "__main__":

    print("\n===== GROQ API TEST =====")

    question = input("\nEnter your question: ")

    try:

        result = generate_response(question)

        print("\nAI Response:\n")
        print(result["response"])

        print("\n----- TOKEN USAGE -----")

        print("Input Tokens:", result["input_tokens"])
        print("Output Tokens:", result["output_tokens"])

    except Exception as error:

        print("\nError:", error)
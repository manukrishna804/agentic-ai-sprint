import os

from dotenv import load_dotenv
from google import genai


# Load environment variables
load_dotenv(override=True)


# Model configuration
MODEL = "gemini-3.1-flash-lite"


def get_gemini_client():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found!")

    client = genai.Client(api_key=api_key)

    return client


def generate_response(prompt):

    client = get_gemini_client()

    response = client.models.generate_content(

        model=MODEL,

        contents=prompt,

        config={
            "system_instruction": (
                "You are a helpful AI assistant. "
                "Explain technical concepts clearly."
            ),
            "temperature": 0.3,
            "max_output_tokens": 512
        }

    )

    answer = response.text or ""

    usage = response.usage_metadata

    return {
        "response": answer,
        "input_tokens": (
            usage.prompt_token_count if usage else 0
        ),
        "output_tokens": (
            usage.candidates_token_count if usage else 0
        )
    }


if __name__ == "__main__":

    print("\n===== GEMINI API TEST =====")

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

    finally:

        pass
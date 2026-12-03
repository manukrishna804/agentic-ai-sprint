import os
import time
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

    start_time = time.perf_counter()
    first_token_time = None
    full_response = ""

    stream = client.models.generate_content_stream(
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

    print("\nAI Response:\n")

    input_tokens = 0
    output_tokens = 0

    for chunk in stream:
        content = chunk.text

        if content:
            if first_token_time is None:
                first_token_time = time.perf_counter()

            print(content, end="", flush=True)
            full_response += content

        if chunk.usage_metadata:
            input_tokens = chunk.usage_metadata.prompt_token_count or 0
            output_tokens = chunk.usage_metadata.candidates_token_count or 0

    end_time = time.perf_counter()

    ttft = (
        first_token_time - start_time
        if first_token_time else 0
    )

    total_latency = end_time - start_time

    return {
        "response": full_response,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "ttft": round(ttft, 4),
        "total_latency": round(total_latency, 4)
}
if __name__ == "__main__":
    print("\n===== GEMINI STREAMING CHATBOT =====")

    question = input("\nEnter your question: ")

    try:
        result = generate_response(question)

        print("\n\n----- PERFORMANCE METRICS -----")
        print("Model:", MODEL)
        print("TTFT:", result["ttft"], "seconds")
        print("Total Latency:", result["total_latency"], "seconds")
        print("Input Tokens:", result["input_tokens"])
        print("Output Tokens:", result["output_tokens"])

    except Exception as error:
        print("\nError:", error)
import os
import time
from dotenv import load_dotenv
from google import genai
from src.logger import log_metrics, calculate_cost


# Load environment variables
load_dotenv(override=True)


# Model configuration
MODEL = "gemini-3.1-flash-lite"
conversation_history = []


def get_gemini_client():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found!")

    client = genai.Client(api_key=api_key)

    return client


def generate_response(prompt):
    client = get_gemini_client()

    user_message = {
    "role": "user",
    "parts": [{"text": prompt}]
    }

    messages = conversation_history + [user_message]

    start_time = time.perf_counter()
    first_token_time = None
    full_response = ""

    stream = client.models.generate_content_stream(
        model=MODEL,
        contents=messages,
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
    log_metrics(
    model=MODEL,
    input_tokens=input_tokens,
    output_tokens=output_tokens,
    ttft=round(ttft, 4),
    total_latency=round(total_latency, 4),
    estimated_cost=calculate_cost(MODEL, input_tokens, output_tokens)
    )
    conversation_history.append(user_message)

    conversation_history.append({
    "role": "model",
    "parts": [{"text": full_response}]
})

    return {
        "response": full_response,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "ttft": round(ttft, 4),
        "total_latency": round(total_latency, 4)
    }
if __name__ == "__main__":
    print("\n===== GEMINI CHATBOT WITH MEMORY =====")
    print("Type 'exit' to end the conversation.")

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            print("Conversation ended.")
            break

        try:
            result = generate_response(question)

            print("\n")
            print("TTFT:", result["ttft"], "seconds")
            print("Total Latency:", result["total_latency"], "seconds")

        except Exception as error:
            print("\nError:", error)
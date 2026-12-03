import os
import time
from dotenv import load_dotenv
from groq import Groq
from src.logger import log_metrics, calculate_cost
SYSTEM_PROMPT = (
        "You are a helpful AI assistant. "
        "Explain technical concepts clearly."
    )

conversation_history = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
    ]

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

    conversation_history.append({
        "role": "user",
        "content": prompt
    })

    messages = conversation_history
    print("\nDEBUG - Conversation History:")
    for message in messages:
        print(message["role"], ":", message["content"][:100])

    start_time = time.perf_counter()

    first_token_time = None

    full_response = ""

    stream = client.chat.completions.create(

        model=MODEL,

        messages=messages,

        temperature=0.3,

        max_completion_tokens=512,

        stream=True,


    )

    print("\nAI Response:\n")

    usage = None

    for chunk in stream:

        if chunk.usage:
            usage = chunk.usage

        if not chunk.choices:
            continue

        content = chunk.choices[0].delta.content

        if content:

            if first_token_time is None:
                first_token_time = time.perf_counter()

            print(content, end="", flush=True)

            full_response += content

    end_time = time.perf_counter()

    ttft = (
        first_token_time - start_time
        if first_token_time else 0
    )

    total_latency = end_time - start_time

    input_tokens = usage.prompt_tokens if usage else 0

    output_tokens = usage.completion_tokens if usage else 0
    log_metrics(
        model=MODEL,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        ttft=round(ttft, 4),
        total_latency=round(total_latency, 4),
        estimated_cost=calculate_cost(MODEL, input_tokens, output_tokens)
    )
    conversation_history.append({
    "role": "assistant",
    "content": full_response
    })

    return {
        "response": full_response,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "ttft": round(ttft, 4),
        "total_latency": round(total_latency, 4)
}

if __name__ == "__main__":
    print("\n===== GROQ CHATBOT WITH MEMORY =====")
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
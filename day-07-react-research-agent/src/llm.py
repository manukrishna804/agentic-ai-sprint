import os
import time

from groq import Groq
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL = os.getenv("GROQ_MODEL")

if not API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")

if not MODEL:
    raise ValueError("GROQ_MODEL is missing from .env")


client = Groq(api_key=API_KEY)


def get_llm_response(messages, temperature=0.2):

    start_time = time.perf_counter()

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=temperature,
            response_format={"type": "json_object"}
        )

        end_time = time.perf_counter()

        content = response.choices[0].message.content
        usage = response.usage

        token_usage = {
            "prompt_tokens": usage.prompt_tokens if usage else 0,
            "completion_tokens": usage.completion_tokens if usage else 0,
            "total_tokens": usage.total_tokens if usage else 0
        }

        latency = round(end_time - start_time, 3)

        return {
            "content": content,
            "usage": token_usage,
            "latency_seconds": latency,
            "model": MODEL
        }

    except Exception as e:
        raise RuntimeError(
            f"Groq API request failed: {e}"
        ) from e
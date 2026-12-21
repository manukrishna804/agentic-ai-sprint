import time
from langfuse import get_client

from src.optimization.cache_manager import (
    initialize_cache,
    get_cached_response,
    save_response
)

from src.optimization.model_router import select_model
from groq import Groq
import os

from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
langfuse = get_client()


def agentops_call(question):

    start = time.perf_counter()

    with langfuse.start_as_current_observation(
        as_type="span",
        name="agentops-execution",
        input={"question": question}
    ) as span:

        cached = get_cached_response(question)

        if cached is not None:

            latency = round(time.perf_counter() - start, 4)

            result = {
                "answer": cached["answer"],
                "model": cached["model"],
                "cache_status": "HIT",
                "latency": latency
            }

            span.update(
                output=result,
                metadata={
                    "cache_status": "HIT",
                    "model": cached["model"],
                    "latency": latency
                }
            )

            return result

        model, complexity = select_model(question)

        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": question}
            ],
            temperature=0.3,
            max_tokens=300
        )

        answer = response.choices[0].message.content

        save_response(
            question,
            {
                "answer": answer,
                "model": model
            }
        )

        latency = round(time.perf_counter() - start, 4)

        result = {
            "answer": answer,
            "model": model,
            "complexity": complexity,
            "cache_status": "MISS",
            "latency": latency
        }

        span.update(
            output=result,
            metadata={
                "cache_status": "MISS",
                "model": model,
                "complexity": complexity,
                "latency": latency
            }
        )

        return result
if __name__ == "__main__":

    initialize_cache()

    question = "Explain how multi-agent collaboration works in AI."

    print("\n========== FIRST REQUEST ==========")

    first = agentops_call(question)

    print("Model:", first["model"])
    print("Cache:", first["cache_status"])
    print("Latency:", first["latency"])

    print("\n========== SECOND REQUEST ==========")

    second = agentops_call(question)

    print("Model:", second["model"])
    print("Cache:", second["cache_status"])
    print("Latency:", second["latency"])
    langfuse.flush()
    print("\nLangfuse traces submitted successfully!")
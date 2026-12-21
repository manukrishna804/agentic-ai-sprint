import time
import os

from groq import Groq
from dotenv import load_dotenv
from langfuse import get_client

from src.optimization.cache_manager import (
    initialize_cache,
    get_cached_response,
    save_response
)

from src.optimization.execution_tracker import (
    save_execution,
    initialize_execution_history
)

from src.optimization.model_router import select_model


# Load environment variables
load_dotenv()

# Initialize clients
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
langfuse = get_client()


def agentops_call(question):

    start = time.perf_counter()

    with langfuse.start_as_current_observation(
        as_type="span",
        name="agentops-execution",
        input={"question": question}
    ) as span:

        # ----------------------------------
        # 1. CHECK RESPONSE CACHE
        # ----------------------------------

        cached = get_cached_response(question)

        # ----------------------------------
        # 2. CACHE HIT
        # ----------------------------------

        if cached is not None:

            latency = round(time.perf_counter() - start, 4)

            result = {
                "answer": cached["answer"],
                "model": cached["model"],
                "complexity": "cached",
                "cache_status": "HIT",
                "input_tokens": 0,
                "output_tokens": 0,
                "latency": latency
            }

            # Save execution history
            save_execution(
                question=question,
                model=cached["model"],
                complexity="cached",
                cache_status="HIT",
                input_tokens=0,
                output_tokens=0,
                latency=latency
            )

            # Langfuse tracking
            span.update(
                output=result,
                metadata={
                    "cache_status": "HIT",
                    "model": cached["model"],
                    "latency": latency
                }
            )

            return result

        # ----------------------------------
        # 3. CACHE MISS - MODEL ROUTING
        # ----------------------------------

        model, complexity = select_model(question)

        # ----------------------------------
        # 4. CALL GROQ LLM
        # ----------------------------------

        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": question}
            ],
            temperature=0.3,
            max_tokens=300
        )

        answer = response.choices[0].message.content or ""

        # Extract actual token usage
        input_tokens = response.usage.prompt_tokens
        output_tokens = response.usage.completion_tokens

        # Calculate execution latency
        latency = round(time.perf_counter() - start, 4)

        # ----------------------------------
        # 5. SAVE RESPONSE IN CACHE
        # ----------------------------------

        save_response(
            question,
            {
                "answer": answer,
                "model": model
            }
        )

        # ----------------------------------
        # 6. SAVE EXECUTION HISTORY
        # ----------------------------------

        save_execution(
            question=question,
            model=model,
            complexity=complexity,
            cache_status="MISS",
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            latency=latency
        )

        # ----------------------------------
        # 7. PREPARE RESULT
        # ----------------------------------

        result = {
            "answer": answer,
            "model": model,
            "complexity": complexity,
            "cache_status": "MISS",
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "latency": latency
        }

        # ----------------------------------
        # 8. LANGFUSE TRACKING
        # ----------------------------------

        span.update(
            output=result,
            metadata={
                "cache_status": "MISS",
                "model": model,
                "complexity": complexity,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "latency": latency
            }
        )

        return result


# ----------------------------------
# MAIN EXECUTION
# ----------------------------------

if __name__ == "__main__":

    # Initialize databases
    initialize_cache()
    initialize_execution_history()

    question = "How does an AI agent use reflection to improve its decisions?"

    print("\n========== FIRST REQUEST ==========")

    first = agentops_call(question)

    print("Model:", first["model"])
    print("Cache:", first["cache_status"])
    print("Input Tokens:", first["input_tokens"])
    print("Output Tokens:", first["output_tokens"])
    print("Latency:", first["latency"])

    print("\n========== SECOND REQUEST ==========")

    second = agentops_call(question)

    print("Model:", second["model"])
    print("Cache:", second["cache_status"])
    print("Input Tokens:", second["input_tokens"])
    print("Output Tokens:", second["output_tokens"])
    print("Latency:", second["latency"])

    # Flush Langfuse traces
    langfuse.flush()

    print("\nLangfuse traces submitted successfully!")
    print("Execution history saved successfully!")
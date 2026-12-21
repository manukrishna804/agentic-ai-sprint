import os
import time

from dotenv import load_dotenv
from groq import Groq
from langfuse import get_client

load_dotenv()

# Initialize clients
groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

langfuse = get_client()

MODEL = os.getenv("GROQ_MODEL")

INPUT_COST = float(
    os.getenv("MODEL_INPUT_COST_PER_1M", 0)
)

OUTPUT_COST = float(
    os.getenv("MODEL_OUTPUT_COST_PER_1M", 0)
)


def tracked_llm_call(prompt):

    start_time = time.perf_counter()

    with langfuse.start_as_current_observation(
        as_type="generation",
        name="tracked-llm-call",
        model=MODEL,
        input={"prompt": prompt}
    ) as generation:

        try:

            response = groq_client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    temperature=0.3,
    max_tokens=500
)

            latency = time.perf_counter() - start_time

            answer = response.choices[0].message.content

            # Token usage
            input_tokens = response.usage.prompt_tokens
            output_tokens = response.usage.completion_tokens

            total_tokens = input_tokens + output_tokens

            # Estimated API cost
            input_cost = (
                input_tokens * INPUT_COST / 1_000_000
            )

            output_cost = (
                output_tokens * OUTPUT_COST / 1_000_000
            )

            total_cost = input_cost + output_cost

            # Update Langfuse generation
            generation.update(
                output=answer,

                usage_details={
                    "input_tokens": input_tokens,
                    "output_tokens": output_tokens,
                    "total_tokens": total_tokens
                },

                cost_details={
                    "input_cost": input_cost,
                    "output_cost": output_cost,
                    "total_cost": total_cost
                },

                metadata={
                    "latency_seconds": round(latency, 4),
                    "status": "success"
                }
            )

            # Print metrics
            print("\n========== LLM METRICS ==========")

            print("Model:", MODEL)
            print("Input Tokens:", input_tokens)
            print("Output Tokens:", output_tokens)
            print("Total Tokens:", total_tokens)

            print("Latency:", round(latency, 4), "seconds")

            print("Estimated Cost: $", round(total_cost, 8))

            print("\n========== RESPONSE ==========")
            print(answer)

            return answer

        except Exception as e:

            generation.update(
                level="ERROR",
                status_message=str(e),
                metadata={"status": "failed"}
            )

            print("LLM Error:", e)

            raise

        finally:

            langfuse.flush()


if __name__ == "__main__":

    query = "Explain how an AI agent works."

    tracked_llm_call(query)
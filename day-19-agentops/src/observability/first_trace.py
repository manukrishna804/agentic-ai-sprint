import os
from dotenv import load_dotenv
from langfuse import get_client

# Load environment variables
load_dotenv()

# Initialize Langfuse
langfuse = get_client()


def simulate_agent():

    with langfuse.start_as_current_observation(
        as_type="span",
        name="agent-execution"
    ) as span:

        print("Agent started...")

        result = "Agent executed successfully!"

        span.update(
            output=result
        )

        print(result)


if __name__ == "__main__":

    simulate_agent()

    langfuse.flush()

    print("Trace submitted to Langfuse!")
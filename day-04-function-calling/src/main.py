import os
import json

from groq import Groq
from dotenv import load_dotenv

from tools import tools

from calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    modulus
)

# Load environment variables
load_dotenv()

# Initialize Groq
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = "openai/gpt-oss-20b"


# Map tool names to Python functions
available_functions = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "power": power,
    "modulus": modulus
}


def run_assistant(user_query):

    messages = [
        {
            "role": "system",
            "content": "You are a helpful calculator assistant. "
                       "Use calculator tools for mathematical calculations."
        },
        {
            "role": "user",
            "content": user_query
        }
    ]

    # FIRST LLM REQUEST
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    response_message = response.choices[0].message

    # Check whether LLM selected a tool
    if response_message.tool_calls:

        # Preserve assistant tool-call message
        messages.append(response_message)

        for tool_call in response_message.tool_calls:

            function_name = tool_call.function.name

            arguments = json.loads(
                tool_call.function.arguments
            )

            print("\nTool Selected:", function_name)
            print("Arguments:", arguments)

            # Execute Python function
            function_to_call = available_functions[function_name]

            result = function_to_call(**arguments)

            print("Tool Result:", result)

            # Send result back to conversation
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })

        # SECOND LLM REQUEST
        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools,
            tool_choice="none"
        )

        return final_response.choices[0].message.content

    else:
        return response_message.content


# Main program
if __name__ == "__main__":

    query = input("\nAsk your calculator assistant: ")

    answer = run_assistant(query)

    print("\nAI Assistant:", answer)
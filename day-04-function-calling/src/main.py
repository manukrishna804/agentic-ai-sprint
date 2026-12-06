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
            "content": (
                "You are an intelligent calculator assistant. "
                "Use calculator tools for every mathematical operation. "
                "For complex tasks, perform calculations step by step. "
                "Use the results of previous tool calls in subsequent calculations. "
                "Never invent mathematical results. "
                "After completing all calculations, provide a detailed final report."
            )
        },
        {
            "role": "user",
            "content": user_query
        }
    ]

    max_iterations = 15

    for iteration in range(max_iterations):

        print(f"\n--- Agent Iteration {iteration + 1} ---")

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        response_message = response.choices[0].message

        messages.append(response_message)

        # Check whether the model requested tool execution
        if not response_message.tool_calls:

            print("\nAgent completed all calculations.")

            return response_message.content

        # Execute all requested tool calls
        for tool_call in response_message.tool_calls:

            function_name = tool_call.function.name

            arguments = json.loads(
                tool_call.function.arguments
            )

            print("\nTool Selected:", function_name)
            print("Arguments:", arguments)

            if function_name not in available_functions:
                raise ValueError(
                    f"Unknown function: {function_name}"
                )

            function_to_call = available_functions[function_name]

            result = function_to_call(**arguments)

            print("Tool Result:", result)

            # Send execution result back to the LLM
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })

    return "Maximum tool-calling iterations reached."

# Main program
if __name__ == "__main__":

    print("\n========== CALCULATOR ASSISTANT ==========")
    print("Enter your complete prompt.")
    print("Type END on a new line when finished.")
    print("==========================================\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    query = "\n".join(lines)

    answer = run_assistant(query)

    print("\nAI Assistant:", answer)
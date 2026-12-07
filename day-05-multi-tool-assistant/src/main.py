import os
import json
import csv
import time

from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

from src.tools import get_weather, get_datetime, web_search


load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=GROQ_API_KEY)

MODEL = "openai/gpt-oss-20b"

MAX_TOOL_ROUNDS = 3

# CSV file location
RESULTS_FILE = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "results.csv"
)

tools = [

    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather information for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city or location"
                    }
                },
                "required": ["city"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_datetime",
            "description": "Get current date and time, find the day of a given date, or calculate days remaining until a target date.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query_type": {
                        "type": "string",
                        "enum": ["current", "day", "days_until"]
                    },
                    "date": {
                        "type": "string",
                        "description": "Date in YYYY-MM-DD format"
                    }
                },
                "required": ["query_type"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web for current information, recent news and general topics. Do not use for weather queries.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query"
                    }
                },
                "required": ["query"]
            }
        }
    }

]


def execute_tool(tool_name, arguments):

    try:

        if tool_name == "get_weather":
            return get_weather(**arguments)

        elif tool_name == "get_datetime":
            return get_datetime(**arguments)

        elif tool_name == "web_search":
            return web_search(**arguments)

        else:
            return {"error": f"Unknown tool: {tool_name}"}

    except Exception as error:

        return {"error": str(error)}


def save_results(metrics):

    file_exists = os.path.isfile(RESULTS_FILE)

    fieldnames = [
        "timestamp",
        "query",
        "selected_tools",
        "tool_calls",
        "latency_seconds",
        "input_tokens",
        "output_tokens",
        "total_tokens",
        "tool_error",
        "error_recovered",
        "status",
        "error_message"
    ]

    with open(RESULTS_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        if not file_exists or os.path.getsize(RESULTS_FILE) == 0:
            writer.writeheader()

        writer.writerow(metrics)

def run_assistant(user_query):

    start_time = time.perf_counter()

    # Metrics initialization
    input_tokens = 0
    output_tokens = 0
    tool_calls_count = 0

    selected_tools = []

    tool_error = False
    error_recovered = False

    status = "Success"
    error_message = ""

    messages = [

        {
            "role": "system",
            "content": (
                "You are a helpful multi-tool AI assistant. "

                "Use get_weather for weather-related queries. "

                "Use get_datetime for date and time queries. "

                "Use web_search for current information and news. "

                "Never use web_search as a fallback for weather queries. "

                "If a tool returns an error, explain the error clearly. "

                "Never repeatedly call a tool that has failed. "

                "Do not invent tool results."
            )
        },

        {
            "role": "user",
            "content": user_query
        }

    ]

    try:

        for round_number in range(MAX_TOOL_ROUNDS):

            # Groq API request
            response = client.chat.completions.create(

                model=MODEL,

                messages=messages,

                tools=tools,

                tool_choice="auto"

            )

            # Collect token usage from every Groq call
            if response.usage:

                input_tokens += response.usage.prompt_tokens

                output_tokens += response.usage.completion_tokens

            assistant_message = response.choices[0].message

            # No tool requested: final response
            if not assistant_message.tool_calls:

                final_answer = assistant_message.content or ""

                if tool_error:
                    error_recovered = bool(final_answer)

                return final_answer

            messages.append(assistant_message)

            # Execute selected tools
            for tool_call in assistant_message.tool_calls:

                tool_name = tool_call.function.name

                arguments = json.loads(
                    tool_call.function.arguments
                )

                tool_calls_count += 1

                selected_tools.append(tool_name)

                print(f"\nTool Selected: {tool_name}")
                print("Arguments:", arguments)

                # Execute tool
                tool_result = execute_tool(
                    tool_name,
                    arguments
                )

                print("Tool Execution Completed.")

                # Check for tool errors
                if isinstance(tool_result, dict) and "error" in tool_result:

                    tool_error = True
                    error_message = str(tool_result["error"])

                # Send tool result back to Groq
                messages.append({

                    "role": "tool",

                    "tool_call_id": tool_call.id,

                    "content": json.dumps(tool_result)

                })

                # Stop further tool calls after an error
                if tool_error:
                    break

            # If a tool failed, request a final answer without more tools
            if tool_error:

                final_response = client.chat.completions.create(

                    model=MODEL,

                    messages=messages,

                    tool_choice="none"

                )

                if final_response.usage:

                    input_tokens += final_response.usage.prompt_tokens

                    output_tokens += final_response.usage.completion_tokens

                final_answer = final_response.choices[0].message.content or ""

                error_recovered = bool(final_answer)

                return final_answer

        return "Maximum tool-call limit reached."

    except Exception as error:

        status = "Failed"
        error_message = str(error)

        return f"An error occurred: {error}"

    finally:

        # Calculate total latency
        end_time = time.perf_counter()

        latency = round(end_time - start_time, 3)

        total_tokens = input_tokens + output_tokens

        # Prepare metrics
        metrics = {

            "timestamp": datetime.now().isoformat(timespec="seconds"),

            "query": user_query,

            "selected_tools": ", ".join(selected_tools),

            "tool_calls": tool_calls_count,

            "latency_seconds": latency,

            "input_tokens": input_tokens,

            "output_tokens": output_tokens,

            "total_tokens": total_tokens,

            "tool_error": tool_error,

            "error_recovered": error_recovered,

            "status": status,

            "error_message": error_message

        }

        # Automatically save results
        save_results(metrics)

        # Display metrics
        print("\n========== QUERY METRICS ==========")

        print("Tool Calls:", tool_calls_count)

        print("Selected Tools:", selected_tools)

        print("Latency:", latency, "seconds")

        print("Input Tokens:", input_tokens)

        print("Output Tokens:", output_tokens)

        print("Total Tokens:", total_tokens)

        print("Tool Error:", tool_error)

        print("Error Recovered:", error_recovered)

        print("Status:", status)

        print("===================================")

        print("\nResults saved to:", RESULTS_FILE)




if __name__ == "__main__":

    print("\n===================================")
    print("   SMART MULTI-TOOL AI ASSISTANT")
    print("===================================")

    print("\nAvailable Tools:")
    print("1. Weather Tool")
    print("2. Date/Time Tool")
    print("3. Web Search Tool")

    print("\nType 'exit' to quit.")

    while True:

        try:

            query = input("\nYou: ").strip()

            if not query:
                continue

            if query.lower() in ["exit", "quit", "bye"]:

                print("\nAssistant: Goodbye!")
                break

            response = run_assistant(query)

            print("\nAssistant:", response)

        except KeyboardInterrupt:

            print("\n\nAssistant: Goodbye!")
            break
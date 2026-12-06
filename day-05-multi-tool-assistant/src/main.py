import os
import json

from dotenv import load_dotenv
from groq import Groq

from src.tools import get_weather, get_datetime, web_search




load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=GROQ_API_KEY)

MODEL = "openai/gpt-oss-20b"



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
                        "enum": ["current", "day", "days_until"],
                        "description": "Type of date/time operation"
                    },
                    "date": {
                        "type": "string",
                        "description": "Date in YYYY-MM-DD format. Required for day and days_until."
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
            "description": "Search the web for current information, recent news, or general topics requiring up-to-date information. Do not use for weather queries.",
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

        return {
            "error": f"Tool execution failed: {str(error)}"
        }




def run_assistant(user_query):

    messages = [

        {
            "role": "system",
            "content": (
                "You are a helpful multi-tool AI assistant. "

                "Use get_weather for all weather-related queries. "

                "Use get_datetime for date and time queries. "

                "Use web_search for current information, recent news "
                "and general web searches. "

                "Never use web_search as a fallback for weather queries. "

                "If a tool returns an error, explain the error to the user. "

                "Never repeatedly call a tool when it has already failed. "

                "Do not invent tool results. "
                "Always provide clear and concise answers."
            )
        },

        {
            "role": "user",
            "content": user_query
        }

    ]

    # Maximum number of tool-calling rounds
    max_tool_rounds = 3

    try:

        for round_number in range(max_tool_rounds):

            # Send query to Groq
            response = client.chat.completions.create(

                model=MODEL,

                messages=messages,

                tools=tools,

                tool_choice="auto"

            )

            assistant_message = response.choices[0].message

            # If no tool is selected, return final response
            if not assistant_message.tool_calls:

                return assistant_message.content or "I couldn't generate a response."

            # Add assistant tool-call message
            messages.append(assistant_message)

            # Execute selected tools
            for tool_call in assistant_message.tool_calls:

                tool_name = tool_call.function.name

                arguments = json.loads(
                    tool_call.function.arguments
                )

                print(f"\nTool Selected: {tool_name}")
                print("Arguments:", arguments)

                # Execute Python function
                tool_result = execute_tool(
                    tool_name,
                    arguments
                )

                print("Tool Execution Completed.")

                # Send result back to Groq
                messages.append({

                    "role": "tool",

                    "tool_call_id": tool_call.id,

                    "content": json.dumps(tool_result)

                })

                # Stop if tool execution returned an error
                if isinstance(tool_result, dict) and "error" in tool_result:

                    messages.append({
                        "role": "system",
                        "content": (
                            "The last tool execution failed. "
                            "Do not call another tool for the same request. "
                            "Explain the error to the user."
                        )
                    })

                    break

        # If the maximum number of rounds is reached
        return "Maximum tool-call limit reached. Please try again."

    except Exception as error:

        return f"An error occurred: {str(error)}"




if __name__ == "__main__":

    print("\n===================================")
    print("   SMART MULTI-TOOL AI ASSISTANT")
    print("===================================")

    print("\nAvailable tools:")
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
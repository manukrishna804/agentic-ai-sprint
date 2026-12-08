import os
import json

from groq import Groq
from dotenv import load_dotenv

from src.tool_schemas import TOOL_SCHEMAS

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = "openai/gpt-oss-20b"


SYSTEM_PROMPT = """
You are the planning engine of an autonomous mathematical agent.

Your responsibility is to solve mathematical queries using Python tools.

IMPORTANT RULES:

1. You MUST use Python tools for mathematical calculations.
2. NEVER calculate numerical results mentally.
3. NEVER finish before all required operations are completed.
4. Select exactly ONE action per response.
5. Use previous observations to decide the next action.
6. Do not repeat completed operations.
7. You are NOT allowed to use native API function calling.
8. Return your decision as a JSON object only.

AVAILABLE ACTIONS:

calculator:
Parameters: a, b, operation
Operations: add, subtract, multiply, divide

power:
Parameters: base, exponent

square_root:
Parameters: number

percentage:
Parameters: number, percent

statistics:
Parameters: numbers, operation
Operations: mean, median

finish:
Parameters: answer

REQUIRED JSON FORMAT:

{
    "action": "tool_name",
    "parameters": {},
    "reason": "Explanation"
}

IMPORTANT:
The key must be called "action", NOT "name".
The key must be called "parameters", NOT "arguments".

Never return native function-call instructions.
Never invent tool observations.
Return exactly one JSON object.
"""


def get_next_action(user_query, observations):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": json.dumps({
                "user_query": user_query,
                "available_tools": TOOL_SCHEMAS,
                "observations": observations
            })
        }
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0,
        response_format={"type": "json_object"},
        tool_choice="none"
    )

    message = response.choices[0].message

    # Check whether the model attempted native tool calling.
    if message.tool_calls:
        raise ValueError(
            "Planner returned a native tool call instead of JSON."
        )

    content = message.content

    if not content:
        raise ValueError("Planner returned an empty response.")

    action = json.loads(content)

    if not isinstance(action, dict):
        raise ValueError("Planner response must be a JSON object.")

    if "action" not in action or "parameters" not in action:
        raise ValueError("Invalid planner response structure.")

    return action, response.usage
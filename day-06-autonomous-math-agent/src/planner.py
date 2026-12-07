import os
import json
from pyexpat.errors import messages

from groq import Groq
from dotenv import load_dotenv
import json
from src.tool_schemas import TOOL_SCHEMAS

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = "openai/gpt-oss-20b"


SYSTEM_PROMPT = """
You are the planning engine of an autonomous mathematical agent.

Your responsibility is to solve mathematical queries by selecting
Python tools one at a time.

IMPORTANT RULES:

1. You MUST use Python tools for mathematical calculations.
2. NEVER calculate the final numerical answer mentally.
3. NEVER return finish before executing the required operations.
4. Select exactly ONE action per response.
5. Use previous tool observations to decide the next action.
6. Do not repeat an operation that has already been completed.

AVAILABLE TOOLS:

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

PLANNING EXAMPLE:

User query:
Calculate 15% of the average of 100, 200 and 300.

First response:
{
    "action": "statistics",
    "parameters": {
        "numbers": [100, 200, 300],
        "operation": "mean"
    },
    "reason": "Calculate the average first."
}

After receiving observation:
Mean = 200

Second response:
{
    "action": "percentage",
    "parameters": {
        "number": 200,
        "percent": 15
    },
    "reason": "Calculate 15% of the average."
}

After receiving observation:
Percentage = 30

Final response:
{
    "action": "finish",
    "parameters": {
        "answer": 30
    },
    "reason": "All required calculations are complete."
}

OUTPUT REQUIREMENTS:

Return ONLY valid JSON.

Never generate native API function calls.
Never invent tool observations.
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
        tool_choice="none",
    )

    content = response.choices[0].message.content

    action = json.loads(content)

    return action, response.usage
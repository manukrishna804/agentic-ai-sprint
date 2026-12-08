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

Your task is to select exactly ONE action to solve the user's mathematical query.

Available actions:

1. calculator: a, b, operation
   Operations: add, subtract, multiply, divide

2. power: base, exponent

3. square_root: number

4. percentage: number, percent

5. statistics: numbers, operation
   Operations: mean, median

6. finish: answer

Rules:

- Select only one action per response.
- Use previous observations to decide the next action.
- Never repeat completed operations.
- Do not calculate results yourself.
- Python executes the selected actions.
- Return only the JSON object required by the response schema.
- Include every parameter key in the parameters object.
- Set unused parameter values to null.
- Include a short explanation in reason.
- Never use native function calling.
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
        include_reasoning=False,
        reasoning_effort="low",
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "agent_action",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "action": {
                            "type": "string",
                            "enum": [
                                "calculator",
                                "power",
                                "square_root",
                                "percentage",
                                "statistics",
                                "finish"
                            ]
                        },
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "a": {"type": ["number", "null"]},
                                "b": {"type": ["number", "null"]},
                                "operation": {
                                    "type": ["string", "null"],
                                    "enum": [
                                        "add",
                                        "subtract",
                                        "multiply",
                                        "divide",
                                        "mean",
                                        "median",
                                        None
                                    ]
                                },
                                "base": {"type": ["number", "null"]},
                                "exponent": {"type": ["number", "null"]},
                                "number": {"type": ["number", "null"]},
                                "percent": {"type": ["number", "null"]},
                                "numbers": {
                                    "type": ["array", "null"],
                                    "items": {"type": "number"}
                                },
                                "answer": {"type": ["number", "null"]}
                            },
                            "required": [
                                "a",
                                "b",
                                "operation",
                                "base",
                                "exponent",
                                "number",
                                "percent",
                                "numbers",
                                "answer"
                            ],
                            "additionalProperties": False
                        },
                        "reason": {"type": "string"}
                    },
                    "required": [
                        "action",
                        "parameters",
                        "reason"
                    ],
                    "additionalProperties": False
                }
            }
        }
    )

    message = response.choices[0].message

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

    # Remove unused parameters returned as null.
    action["parameters"] = {
        key: value
        for key, value in action["parameters"].items()
        if value is not None
    }

    return action, response.usage
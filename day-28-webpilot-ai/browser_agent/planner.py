import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def create_task_plan(user_instruction: str):

    system_prompt = """
    You are an AI browser task planner.

    Convert the user's instruction into a structured JSON plan.

    Supported actions:
    - navigate
    - search
    - extract
    - screenshot

    Return a JSON object with these fields:

    {
        "task": "short task description",
        "keyword": "search keyword",
        "actions": ["navigate", "search", "extract"],
        "output_fields": ["title", "price", "url"]
    }

    Rules:
    - Return only valid JSON.
    - Never generate executable code.
    - Never invent information.
    - Use only supported actions.
    """

    try:

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",

            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_instruction
                }
            ],

            temperature=0,

            response_format={
                "type": "json_object"
            }
        )

        result = response.choices[0].message.content

        print("\n[DEBUG] Raw Groq Response:")
        print(repr(result))

        if not result:
            raise ValueError("Groq returned an empty response")

        plan = json.loads(result)

        # Validate required fields
        required_fields = [
            "task",
            "keyword",
            "actions",
            "output_fields"
        ]

        for field in required_fields:
            if field not in plan:
                raise ValueError(
                    f"Missing required field: {field}"
                )

        allowed_actions = {
            "navigate",
            "search",
            "extract",
            "screenshot"
        }

        if not isinstance(plan["actions"], list):
            raise ValueError("Actions must be a list")

        if not all(
            action in allowed_actions
            for action in plan["actions"]
        ):
            raise ValueError("Unsupported browser action")

        return plan

    except Exception as e:

        print(f"\n[Planner Error] {e}")

        raise

    result = response.choices[0].message.content

    return json.loads(result)
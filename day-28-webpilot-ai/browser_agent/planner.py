    
import os
import json
import re

from groq import Groq
from dotenv import load_dotenv


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# Available browser tools
AVAILABLE_TOOLS = {
    "navigate": "Open the requested website.",
    "search": "Search for a keyword using a website search field.",
    "extract": "Extract relevant information from the webpage.",
    "screenshot": "Capture a screenshot of the current webpage."
}


def create_task_plan(
    user_instruction: str,
    previous_feedback: str = ""
):

    system_prompt = f"""
You are the planning brain of WebPilot AI,
an intelligent autonomous browser agent.

Understand the user's goal and select appropriate browser tools.

The website URL is already provided separately.
Never ask the user for a URL.

AVAILABLE TOOLS:
{json.dumps(AVAILABLE_TOOLS, indent=2)}

Return ONLY one valid JSON object with these fields:

{{
    "task": "Short task description",
    "keyword": "Search keyword or empty string",
    "actions": ["navigate", "extract"],
    "output_fields": ["title", "description"],
    "reasoning": "Brief explanation"
}}

PLANNING RULES:

1. Always include navigate as the first action.
2. Select search when the user requests a website search.
3. Select extract when information collection is requested.
4. Select screenshot when a screenshot is requested.
5. Identify output fields from the user's instruction.
6. Do not include unrelated output fields.
7. Use only the available browser tools.
8. Never generate executable code.
9. Do not ask for the website URL.
10. Return valid JSON only, without Markdown or code fences.

PREVIOUS ATTEMPT FEEDBACK:
{previous_feedback if previous_feedback else "No previous attempt."}

Use the feedback to improve the next plan.
"""

    try:

        print("\n[Planner] Sending instruction to Groq...")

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

            max_tokens=1000
        )

        result = response.choices[0].message.content

        print("\n[DEBUG] Raw Groq Response:")
        print(repr(result))

        if not result:
            raise ValueError("Groq returned an empty response")

        # Remove Markdown code fences if present
        result = result.strip()

        result = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            result,
            flags=re.IGNORECASE
        ).strip()

        # Parse JSON
        plan = json.loads(result)

        # Validate required fields
        required_fields = [
            "task",
            "keyword",
            "actions",
            "output_fields",
            "reasoning"
        ]

        for field in required_fields:

            if field not in plan:
                raise ValueError(
                    f"Missing required field: {field}"
                )

        # Validate data types
        if not isinstance(plan["actions"], list):
            raise ValueError("Actions must be a list")

        if not isinstance(plan["output_fields"], list):
            raise ValueError("Output fields must be a list")

        if not plan["actions"]:
            raise ValueError("Planner returned empty actions")

        # Validate supported actions
        allowed_actions = set(AVAILABLE_TOOLS.keys())

        if not all(
            action in allowed_actions
            for action in plan["actions"]
        ):
            raise ValueError("Unsupported browser action")

        # Navigation must be first
        if plan["actions"][0] != "navigate":
            raise ValueError("Navigation must be first")

        # Remove duplicate actions
        plan["actions"] = list(
            dict.fromkeys(plan["actions"])
        )

        # Normalize keyword
        plan["keyword"] = str(
            plan.get("keyword", "")
        ).strip()

        print("\n[Planner] Task plan generated successfully.")

        return plan

    except json.JSONDecodeError as e:

        print(f"\n[Planner JSON Error] {e}")

        raise ValueError(
            "Groq returned invalid JSON. Check the model response."
        ) from e

    except Exception as e:

        print(f"\n[Planner Error] {e}")

        raise

import os
import json

from groq import Groq
from dotenv import load_dotenv


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_workflow(user_request: str):

    prompt = f"""
    You are an expert AI frontend development workflow planner.

    Your task is to convert the user's natural-language
    website request into an executable workflow.

    The platform generates simple frontend websites
    using HTML, CSS and vanilla JavaScript.

    Available operations:

    1. generate_website
       Generate HTML, CSS and JavaScript files
       based on the user's prompt.

    2. validate_website
       Validate generated files and their references.

    3. start_website
       Start a local HTTP server for the website.

    4. open_website
       Open the running website in the browser.

    User Request:
    {user_request}

    Return valid JSON in this format:

    {{
        "workflow_name": "AI Website Generation",
        "steps": [
            {{
                "step_id": "step_1",
                "action": "generate_website",
                "name": "Generate Website",
                "description": "Generate website source files"
            }},
            {{
                "step_id": "step_2",
                "action": "validate_website",
                "name": "Validate Website",
                "description": "Validate generated website files"
            }},
            {{
                "step_id": "step_3",
                "action": "start_website",
                "name": "Start Website Server",
                "description": "Run the generated website locally"
            }},
            {{
                "step_id": "step_4",
                "action": "open_website",
                "name": "Open Website",
                "description": "Open the website in the browser"
            }}
        ]
    }}

    Rules:

    - Use only the four available operations.
    - Always include all four operations.
    - Maintain the exact logical order shown above.
    - Do not invent additional operations.
    - Do not generate shell commands.
    - Do not attempt to install dependencies.
    - Return JSON only.
    """

    response = client.chat.completions.create(

        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "system",
                "content": (
                    "You are an AI website generation "
                    "workflow planner."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.2,

        response_format={
            "type": "json_object"
        }
    )

    result = json.loads(
        response.choices[0].message.content
    )

    allowed_actions = {
        "generate_website",
        "validate_website",
        "start_website",
        "open_website"
    }

    if "steps" not in result:
        raise ValueError("Planner did not return workflow steps.")

    for step in result["steps"]:

        if step["action"] not in allowed_actions:

            raise ValueError(
                f"Unsupported action: {step['action']}"
            )

    expected_actions = [
        "generate_website",
        "validate_website",
        "start_website",
        "open_website"
    ]

    actual_actions = [
        step["action"] for step in result["steps"]
    ]

    if actual_actions != expected_actions:

        raise ValueError(
            "Planner returned an invalid workflow sequence."
        )

    return result
import os
import json

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def reflect_on_task(instruction: str, browser_content: str):

    prompt = f"""
You are the reflection component of an autonomous browser agent.

USER GOAL:
{instruction}

OBSERVED WEBSITE CONTENT:
{browser_content[:8000]}

Evaluate whether the user's goal has been achieved.

Return JSON with these fields:

{{
    "completed": true,
    "reason": "Explanation of your decision",
    "next_action": "What the agent should do next if incomplete"
}}

Rules:
1. Set completed to true only if sufficient evidence exists.
2. If the required information is missing, set completed to false.
3. Do not claim success without evidence.
4. If incomplete, suggest a practical next action.
5. Return valid JSON only.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        response_format={"type": "json_object"}
    )

    result = response.choices[0].message.content

    if not result:
        raise ValueError("Empty reflection response")

    return json.loads(result)
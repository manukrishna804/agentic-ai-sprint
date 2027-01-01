import os
import json
from groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


class ExtractedItem(BaseModel):

    title: str = Field(
        description="Title or name of the extracted item"
    )

    description: str = Field(
        default="",
        description="Short description"
    )

    url: str = Field(
        default="",
        description="Related URL if available"
    )


class ExtractionResult(BaseModel):

    items: List[ExtractedItem]


def extract_structured_data(
    content: str,
    requested_fields: list
):

    prompt = f"""
    Extract useful information from the following website content.

    Requested fields:
    {requested_fields}

    Website content:
    {content[:12000]}

    Return JSON in this format:

    {{
        "items": [
            {{
                "title": "item title",
                "description": "item description",
                "url": "item URL"
            }}
        ]
    }}

    Rules:
    - Extract only information present in the content.
    - Never invent prices, URLs or descriptions.
    - If information is unavailable, use an empty string.
    - Return valid JSON only.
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

        response_format={
            "type": "json_object"
        }
    )

    raw_result = response.choices[0].message.content

    if not raw_result:
        raise ValueError("Empty extraction response")

    data = json.loads(raw_result)

    validated = ExtractionResult.model_validate(data)

    return validated
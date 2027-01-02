
import os
import json
import re

from typing import List, Dict, Any
from groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel, Field


load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


class ExtractionResult(BaseModel):
    items: List[Dict[str, Any]] = Field(
        description="Extracted website information"
    )


def extract_structured_data(content: str, requested_fields: list):

    if not content:
        raise ValueError("No website content available.")

    if not requested_fields:
        raise ValueError("No extraction fields specified.")

    fields = list(dict.fromkeys(requested_fields))

    prompt = f"""
You are an intelligent website data extraction agent.

Extract structured information from the website content.

REQUESTED FIELDS:
{json.dumps(fields)}

WEBSITE CONTENT:
{content[:12000]}

RULES:
1. Extract only the requested fields.
2. Preserve exact field names.
3. Extract multiple records whenever available.
4. Never invent information.
5. Use empty strings for unavailable values.
6. Do not include additional fields.
7. Return valid JSON only.

Return this structure:
{{
    "items": [
        {{
            "title": "Example",
            "description": "Example description"
        }}
    ]
}}
"""

    try:

        print("\n[Extractor] Sending content to Groq...")

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0,
            max_tokens=4000,
            response_format={"type": "json_object"}
        )

        raw_result = response.choices[0].message.content

        print("\n[DEBUG] Extraction response:")
        print(repr(raw_result))

        if not raw_result:
            raise ValueError(
                "Groq returned an empty extraction response. "
                f"Finish reason: {response.choices[0].finish_reason}"
            )

        raw_result = re.sub(
            r"^```(?:json)?\s*|\s*```$",
            "",
            raw_result.strip(),
            flags=re.IGNORECASE
        ).strip()

        data = json.loads(raw_result)

        validated = ExtractionResult.model_validate(data)

        cleaned_items = []

        for item in validated.items:

            cleaned_items.append({
                field: item.get(field, "")
                for field in fields
            })

        print(
            f"[Extractor] Successfully extracted "
            f"{len(cleaned_items)} records."
        )

        return ExtractionResult(items=cleaned_items)

    except Exception as e:

        print(f"\n[Extraction Error] {e}")
        raise

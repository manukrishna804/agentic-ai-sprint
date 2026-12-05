import os
import json

from dotenv import load_dotenv
from groq import Groq
from pydantic import ValidationError

from src.schemas import Candidate


load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-20b"
MAX_RETRIES = 3


def extract_candidate(text: str) -> Candidate:
    """
    Extract candidate information using Groq.
    Validate the response using Pydantic.
    Retry if JSON parsing or validation fails.
    """

    messages = [
        {
            "role": "system",
            "content": """
            You are an information extraction assistant.

            Extract candidate information from the provided text.

            Rules:
            1. Extract only information explicitly present.
            2. Never invent missing information.
            3. Use null for missing optional fields.
            4. Use an empty list if no skills are mentioned.
            5. Age must be an integer.
            6. Follow the provided JSON schema.
            """
        },
        {
            "role": "user",
            "content": f"Extract candidate information from this text:\n\n{text}"
        }
    ]

    for attempt in range(1, MAX_RETRIES + 1):

        print(f"\nAttempt {attempt}/{MAX_RETRIES}")

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "candidate_extraction",
                    "strict": False,
                    "schema": Candidate.model_json_schema()
                }
            },
            temperature=0
        )

        result = response.choices[0].message.content

        try:
            if not result:
                raise ValueError("Empty response from model.")

            candidate_data = json.loads(result)

            candidate = Candidate.model_validate(candidate_data)

            print("Validation successful!")

            return candidate

        except (json.JSONDecodeError, ValidationError, ValueError) as error:

            print(f"Validation failed: {error}")

            if attempt == MAX_RETRIES:
                raise ValueError(
                    f"Extraction failed after {MAX_RETRIES} attempts."
                ) from error

            messages.append({
                "role": "assistant",
                "content": result or ""
            })

            messages.append({
                "role": "user",
                "content": f"""
                Your previous response failed validation.

                Error:
                {error}

                Correct the response using the original candidate text.
                Return only corrected JSON matching the required schema.
                Do not invent missing information.
                """
            })

    raise ValueError("Unexpected extraction failure.")
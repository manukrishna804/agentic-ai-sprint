import os
import json

from dotenv import load_dotenv
from groq import Groq, APIConnectionError, RateLimitError, InternalServerError
from pydantic import ValidationError

from src.schemas import Candidate

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-20b"
MAX_RETRIES = 3


def extract_candidate(text: str, return_metadata: bool = False):
    """
    Extract candidate information using Groq.
    Validate the response using Pydantic.
    Retry if API, JSON parsing or validation fails.
    """

    messages = [
        {
            "role": "system",
            "content": """
You are an expert candidate information extraction assistant.

Extract candidate information from the provided text.

Rules:

1. Extract only information explicitly present.
2. Never invent missing information.
3. Use null for missing optional fields.
4. Use an empty list if no skills are mentioned.
5. Age must be an integer.
6. Follow the provided JSON schema.

JOB ROLE EXTRACTION RULES:

- Extract only the actual job title.
- Do not include words such as positions, jobs,
  opportunities, vacancies or role.
- Return a concise, standardized job title.
- Do not include the surrounding sentence.

Examples:

Input: Interested in Backend Developer positions.
Output: Backend Developer

Input: Looking for Data Analyst jobs.
Output: Data Analyst

Input: Wants to work as a Software Engineer.
Output: Software Engineer
""",
        },
        {
            "role": "user",
            "content": f"Extract candidate information from this text:\n\n{text}",
        },
    ]

    total_prompt_tokens = 0
    total_completion_tokens = 0

    for attempt in range(1, MAX_RETRIES + 1):

        print(f"\nAttempt {attempt}/{MAX_RETRIES}")

        # STEP 1: Call Groq API
        try:

            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                response_format={
                    "type": "json_schema",
                    "json_schema": {
                        "name": "candidate_extraction",
                        "strict": False,
                        "schema": Candidate.model_json_schema(),
                    },
                },
                temperature=0,
            )

        except (APIConnectionError, RateLimitError, InternalServerError) as error:

            print(f"Groq API error: {error}")

            if attempt == MAX_RETRIES:
                raise RuntimeError(
                    f"Groq API failed after {MAX_RETRIES} attempts."
                ) from error

            print("Retrying API request...")
            continue

        # STEP 2: Track token usage
        if response.usage:
            total_prompt_tokens += response.usage.prompt_tokens
            total_completion_tokens += response.usage.completion_tokens

        result = response.choices[0].message.content

        # STEP 3: Parse JSON and validate using Pydantic
        try:

            if not result:
                raise ValueError("Empty response from model.")

            candidate_data = json.loads(result)

            candidate = Candidate.model_validate(candidate_data)

            print("Validation successful!")

            # STEP 4: Return candidate and metadata
            if return_metadata:
                return candidate, {
                    "attempts": attempt,
                    "retries": attempt - 1,
                    "prompt_tokens": total_prompt_tokens,
                    "completion_tokens": total_completion_tokens,
                    "total_tokens": (total_prompt_tokens + total_completion_tokens),
                }

            return candidate

        except (json.JSONDecodeError, ValidationError, ValueError) as error:

            print(f"Validation failed: {error}")

            if attempt == MAX_RETRIES:
                raise ValueError(
                    f"Extraction failed after {MAX_RETRIES} attempts."
                ) from error

            # STEP 5: Ask Groq to correct its previous response
            messages.append({"role": "assistant", "content": result or ""})

            messages.append(
                {
                    "role": "user",
                    "content": f"""
Your previous response failed validation.

Error:
{error}

Correct the response using the original candidate text.
Return only corrected JSON matching the required schema.
Do not invent missing information.
""",
                }
            )

    raise ValueError("Unexpected extraction failure.")

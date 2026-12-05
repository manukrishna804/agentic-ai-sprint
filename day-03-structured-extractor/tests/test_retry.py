import json
from types import SimpleNamespace
from unittest.mock import patch

from src.extractor import extract_candidate


def create_mock_response(data):
    return SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(
                    content=json.dumps(data)
                )
            )
        ],
        usage=SimpleNamespace(
            prompt_tokens=100,
            completion_tokens=50
        )
    )


# First response: Invalid data
invalid_response = {
    "name": "Arun",
    "age": 150,
    "degree": "B.Tech",
    "college": "ABC College",
    "skills": ["Python"],
    "job_role": "Developer"
}


# Second response: Valid data
valid_response = {
    "name": "Arun",
    "age": 22,
    "degree": "B.Tech",
    "college": "ABC College",
    "skills": ["Python"],
    "job_role": "Developer"
}


# Mock Groq API responses
with patch(
    "src.extractor.client.chat.completions.create",
    side_effect=[
        create_mock_response(invalid_response),
        create_mock_response(valid_response)
    ]
):

    candidate, metadata = extract_candidate(
        "My name is Arun. I am 22 years old. I completed B.Tech.",
        return_metadata=True
    )

    print("\nFINAL EXTRACTED DATA:")
    print(candidate.model_dump_json(indent=4))

    print("\nRETRY METADATA:")
    print("Attempts:", metadata["attempts"])
    print("Retries:", metadata["retries"])
    print("Prompt Tokens:", metadata["prompt_tokens"])
    print("Completion Tokens:", metadata["completion_tokens"])
    print("Total Tokens:", metadata["total_tokens"])


# Verify expected results
assert candidate.age == 22
assert metadata["attempts"] == 2
assert metadata["retries"] == 1
assert metadata["prompt_tokens"] == 200
assert metadata["completion_tokens"] == 100
assert metadata["total_tokens"] == 300

print("\nALL RETRY TESTS PASSED!")
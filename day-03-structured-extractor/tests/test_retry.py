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
        ]
    )


invalid_response = {
    "name": "Arun",
    "age": 150,
    "degree": "B.Tech",
    "college": "ABC College",
    "skills": ["Python"],
    "job_role": "Developer"
}

valid_response = {
    "name": "Arun",
    "age": 22,
    "degree": "B.Tech",
    "college": "ABC College",
    "skills": ["Python"],
    "job_role": "Developer"
}


with patch(
    "src.extractor.client.chat.completions.create",
    side_effect=[
        create_mock_response(invalid_response),
        create_mock_response(valid_response)
    ]
):

    candidate = extract_candidate(
        "My name is Arun. I am 22 years old. I completed B.Tech."
    )

    print("\nFINAL EXTRACTED DATA:")
    print(candidate.model_dump_json(indent=4))
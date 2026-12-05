from pydantic import ValidationError
from src.schemas import Candidate


invalid_data = {
    "name": "Arun",
    "age": 150,
    "degree": "B.Tech",
    "college": "ABC College",
    "skills": ["Python"],
    "job_role": "Developer"
}

try:
    candidate = Candidate.model_validate(invalid_data)

    print(candidate.model_dump_json(indent=4))

except ValidationError as error:

    print("\nVALIDATION FAILED!")
    print(error)

    print("\nThe invalid data was successfully rejected.")
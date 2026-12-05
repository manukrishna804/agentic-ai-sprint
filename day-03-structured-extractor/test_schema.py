from src.schemas import Candidate

# Valid candidate information
candidate = Candidate(
    name="Arun",
    age=22,
    degree="B.Tech Computer Science",
    college="ABC College",
    skills=["Python", "Java", "SQL"],
    job_role="Backend Developer"
)

print("VALIDATION SUCCESSFUL")
print(candidate)

# Convert Pydantic object to JSON
print("\nJSON OUTPUT:")
print(candidate.model_dump_json(indent=4))
from pydantic import ValidationError

try:

    candidate = Candidate(
        name="Arun",
        age=150,
        skills=["Python"]
    )

except ValidationError as e:

    print("\nVALIDATION FAILED!")
    print(e)
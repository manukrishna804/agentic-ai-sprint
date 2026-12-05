from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List


class Candidate(BaseModel):

    model_config = ConfigDict(extra="forbid")

    name: str = Field(
        description="Full name of the candidate"
    )

    age: Optional[int] = Field(
        default=None,
        gt=0,
        lt=100,
        description="Age of the candidate"
    )

    degree: Optional[str] = Field(
        default=None,
        description="Educational qualification"
    )

    college: Optional[str] = Field(
        default=None,
        description="Name of the college"
    )

    skills: List[str] = Field(
        default_factory=list,
        description="Technical and professional skills"
    )

    job_role: Optional[str] = Field(
        default=None,
        description="Job role the candidate is interested in"
    )
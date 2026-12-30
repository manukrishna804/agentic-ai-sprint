from typing import Optional
from pydantic import BaseModel, Field


class BugFinding(BaseModel):
    issue: str = Field(
        description="Short title of the identified bug"
    )

    severity: str = Field(
        description="CRITICAL, HIGH, MEDIUM or LOW"
    )

    line_number: Optional[int] = Field(
        default=None,
        description="Line number where the bug occurs"
    )

    description: str = Field(
        description="Detailed explanation of the bug"
    )

    recommendation: str = Field(
        description="Suggested solution"
    )


class BugAnalysis(BaseModel):
    total_issues: int

    findings: list[BugFinding]

    summary: str
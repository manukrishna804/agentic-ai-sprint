from typing import TypedDict, Any, Annotated
import operator


class ReviewState(TypedDict):

    # Input
    code: str

    # Individual agent findings
    bug_findings: list[dict[str, Any]]
    security_findings: list[dict[str, Any]]
    quality_findings: list[dict[str, Any]]

    # Individual agent statuses
    bug_agent_status: str
    security_agent_status: str
    quality_agent_status: str

    # Individual agent execution times
    bug_agent_time: float
    security_agent_time: float
    quality_agent_time: float

    # Agent retry counters
    bug_agent_retries: int
    security_agent_retries: int
    quality_agent_retries: int

    # Total workflow execution time
    total_execution_time: float

    # Combined findings
    all_findings: list[dict[str, Any]]

    # Final report
    final_report: str

    # Error tracking
    errors: Annotated[list[str], operator.add]

    # Combined agent status
    agent_status: dict[str, str]

    # Overall processing status
    processing_status: str
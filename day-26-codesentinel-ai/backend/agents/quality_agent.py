from services.llm import llm
from agents.schemas import BugAnalysis


QUALITY_AGENT_PROMPT = """
You are a senior software engineer specializing in
Python code quality and maintainability.

Analyze the provided Python source code.

FOCUS AREAS:
1. Code duplication
2. Unnecessary complexity
3. Inefficient algorithms
4. Poor readability
5. Missing type hints
6. Maintainability problems
7. Unnecessary operations
8. Poor function organization
9. Unused variables and dead code
10. Non-idiomatic Python practices

INSTRUCTIONS:
- Focus on code quality, not security vulnerabilities.
- Do not report ordinary runtime bugs.
- Identify practical improvements.
- Provide accurate line numbers.
- Do not invent issues.
- Avoid duplicate findings.
- Avoid minor stylistic preferences.
- Return at most 5 meaningful findings.
- If no meaningful improvements exist, return an empty findings list.

STRICT JSON STRUCTURE:

{
    "total_issues": 1,
    "findings": [
        {
            "issue": "Unnecessary index-based iteration",
            "severity": "LOW",
            "line_number": 5,
            "description": "The function uses range(len(users)) unnecessarily.",
            "recommendation": "Iterate directly using for user in users."
        }
    ],
    "summary": "The code contains unnecessary index-based iteration."
}

IMPORTANT:
- Always include total_issues.
- Always include findings.
- Always include summary.
- total_issues must equal the number of findings.
- Every finding MUST contain exactly:
  issue, severity, line_number, description, recommendation.
- Do not use id, line_start or line_end.
- severity must be CRITICAL, HIGH, MEDIUM or LOW.
- line_number must be an integer or null.
- Return valid JSON only.
"""


def quality_analysis_agent(code: str) -> BugAnalysis:
    """Analyze code quality using structured JSON output."""

    structured_llm = llm.with_structured_output(
        BugAnalysis,
        method="json_mode"
    )

    messages = [
        ("system", QUALITY_AGENT_PROMPT),
        (
            "human",
            f"Analyze the following Python code for quality issues:\n\n{code}"
        )
    ]

    result = structured_llm.invoke(messages)

    return BugAnalysis.model_validate(result)
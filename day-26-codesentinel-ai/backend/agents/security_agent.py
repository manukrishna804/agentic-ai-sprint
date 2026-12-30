from services.llm import llm
from agents.schemas import BugAnalysis


SECURITY_AGENT_PROMPT = """
You are an expert application security analyst.

Analyze the provided source code for security vulnerabilities.

Focus on:

1. SQL Injection
2. Command Injection
3. Hardcoded API keys and passwords
4. Insecure deserialization
5. Path traversal
6. Unsafe file handling
7. Weak authentication patterns
8. Sensitive information exposure
9. Unsafe use of eval() and exec()

Instructions:

- Identify genuine security risks.
- Do not invent vulnerabilities.
- Provide accurate line numbers.
- Explain the potential security impact.
- Suggest secure alternatives.
- Do not report ordinary code quality issues.
- If no vulnerabilities exist, return an empty findings list.

Severity:
CRITICAL, HIGH, MEDIUM or LOW.

Return structured findings using the provided schema.
"""


def security_analysis_agent(code: str) -> BugAnalysis:

    structured_llm = llm.with_structured_output(
        BugAnalysis
    )

    messages = [
        ("system", SECURITY_AGENT_PROMPT),
        (
            "human",
            f"Perform a security audit on this code:\n\n{code}"
        )
    ]

    result = structured_llm.invoke(messages)

    return result
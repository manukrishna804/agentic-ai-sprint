
from graph.processor import deduplicate_findings


sample_findings = [
    {
        "issue": "Unsafe use of eval",
        "severity": "HIGH",
        "line_number": 13,
        "description": "Using eval can execute arbitrary code and introduce security risks.",
        "recommendation": "Replace eval with safe alternatives.",
        "agent": "Bug Detection"
    },
    {
        "issue": "Unsafe eval() Usage",
        "severity": "HIGH",
        "line_number": 13,
        "description": "The eval function may execute malicious code if dynamic input is provided.",
        "recommendation": "Avoid using eval.",
        "agent": "Security Analysis"
    },
    {
        "issue": "Missing type hints",
        "severity": "LOW",
        "line_number": 5,
        "description": "Functions lack type annotations.",
        "recommendation": "Add appropriate type hints.",
        "agent": "Code Quality"
    },
    {
        "issue": "Inefficient summation",
        "severity": "MEDIUM",
        "line_number": 19,
        "description": "A manual loop is used instead of Python's built-in sum function.",
        "recommendation": "Use sum(prices).",
        "agent": "Code Quality"
    }
]


if __name__ == "__main__":

    print("\nTesting Semantic Deduplication...\n")

    unique_findings = deduplicate_findings(
        sample_findings,
        threshold=0.85
    )

    print("Original Findings:", len(sample_findings))
    print("Unique Findings:", len(unique_findings))
    print("Duplicates Removed:", len(sample_findings) - len(unique_findings))

    print("\nUNIQUE FINDINGS:")

    for finding in unique_findings:
        print(
            f"\n[{finding['severity']}] {finding['issue']}"
            f"\nAgent: {finding['agent']}"
        )

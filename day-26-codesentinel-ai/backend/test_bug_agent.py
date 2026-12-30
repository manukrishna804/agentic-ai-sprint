from agents.bug_agent import bug_detection_agent


sample_code = """
def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)


def get_user(users, user_id):
    for user in users:
        if user["id"] == user_id:
            return user

    return None
"""


if __name__ == "__main__":

    print("\nRunning Bug Detection Agent...\n")

    result = bug_detection_agent(sample_code)

    print("SUMMARY:")
    print(result.summary)

    print("\nTOTAL ISSUES:", result.total_issues)

    print("\nFINDINGS:")

    for finding in result.findings:

        print("\n--------------------------")

        print("Issue:", finding.issue)
        print("Severity:", finding.severity)
        print("Line:", finding.line_number)
        print("Description:", finding.description)
        print("Recommendation:", finding.recommendation)
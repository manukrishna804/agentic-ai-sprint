from agents.quality_agent import quality_analysis_agent


sample_code = """
def process_users(users):

    result = []

    for i in range(len(users)):

        if users[i]["age"] > 18:
            result.append(users[i]["name"])

    return result


def calculate_total(prices):

    total = 0

    for i in range(len(prices)):
        total = total + prices[i]

    return total
"""


if __name__ == "__main__":

    print("\nRunning Code Quality Agent...\n")

    result = quality_analysis_agent(sample_code)

    print("SUMMARY:")
    print(result.summary)

    print("\nTOTAL ISSUES:", result.total_issues)

    for finding in result.findings:

        print("\n--------------------------")

        print("Issue:", finding.issue)
        print("Severity:", finding.severity)
        print("Line:", finding.line_number)
        print("Description:", finding.description)
        print("Recommendation:", finding.recommendation)
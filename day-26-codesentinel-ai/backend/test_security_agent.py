from agents.security_agent import security_analysis_agent


sample_code = """
import sqlite3
import os

def get_user(username):
    conn = sqlite3.connect("users.db")

    query = "SELECT * FROM users WHERE username = '" + username + "'"

    result = conn.execute(query)

    return result.fetchall()


def execute_command(command):
    os.system(command)


API_KEY = "sk_test_123456789"
"""


if __name__ == "__main__":

    print("\nRunning Security Analysis Agent...\n")

    result = security_analysis_agent(sample_code)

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
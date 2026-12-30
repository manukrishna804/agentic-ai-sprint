import time

from graph.supervisor import review_graph


sample_code = """
import os

API_KEY = "sk_test_123456"

def get_user(user_id):
    query = "SELECT * FROM users WHERE id = " + user_id

    result = []

    for i in range(len(query)):
        result.append(query[i])

    return eval("1 + 2")


def calculate_total(prices):
    total = 0

    for i in range(len(prices)):
        total = total + prices[i]

    return total
"""


if __name__ == "__main__":

    print("\n🚀 Starting CodeSentinel AI Multi-Agent Review...\n")

    # =================================================
    # INITIAL STATE
    # =================================================

    initial_state = {

        # Source code
        "code": sample_code,

        # Individual agent findings
        "bug_findings": [],
        "security_findings": [],
        "quality_findings": [],

        # Individual agent statuses
        "bug_agent_status": "PENDING",
        "security_agent_status": "PENDING",
        "quality_agent_status": "PENDING",

        # Individual agent execution times
        "bug_agent_time": 0.0,
        "security_agent_time": 0.0,
        "quality_agent_time": 0.0,

        # Agent retry counters
        "bug_agent_retries": 0,
        "security_agent_retries": 0,
        "quality_agent_retries": 0,

        # Combined findings
        "all_findings": [],

        # Final report
        "final_report": "",

        # Error tracking
        "errors": [],

        # Combined agent status
        "agent_status": {
            "bug_agent": "PENDING",
            "security_agent": "PENDING",
            "quality_agent": "PENDING",
            "merge": "PENDING",
            "report": "PENDING"
        },

        # Overall processing status
        "processing_status": "STARTED"
    }

    # =================================================
    # EXECUTE WORKFLOW
    # =================================================

    print("Starting parallel agent execution...")

    workflow_start = time.perf_counter()

    result = review_graph.invoke(initial_state)

    workflow_end = time.perf_counter()

    total_execution_time = round(
        workflow_end - workflow_start,
        3
    )

    result["total_execution_time"] = total_execution_time

    # =================================================
    # AGENT EXECUTION SUMMARY
    # =================================================

    print("\n========== AGENT EXECUTION SUMMARY ==========")

    agents = [
        (
            "🐛 BUG AGENT",
            "bug_findings",
            "bug_agent_status"
        ),
        (
            "🔒 SECURITY AGENT",
            "security_findings",
            "security_agent_status"
        ),
        (
            "⚙️ QUALITY AGENT",
            "quality_findings",
            "quality_agent_status"
        )
    ]

    for name, findings_key, status_key in agents:

        print(f"\n{name}")

        print(
            "Status:",
            result.get(status_key, "UNKNOWN")
        )

        print(
            "Findings:",
            len(result.get(findings_key, []))
        )

    # =================================================
    # WORKFLOW STATUS
    # =================================================

    print("\n========== WORKFLOW STATUS ==========")

    for agent, status in result.get(
        "agent_status", {}
    ).items():

        print(f"{agent}: {status}")

    print(
        "\nProcessing Status:",
        result.get("processing_status", "UNKNOWN")
    )

    # =================================================
    # AGENT PERFORMANCE METRICS
    # =================================================

    print("\n========== AGENT PERFORMANCE METRICS ==========")

    agent_metrics = [
        (
            "🐛 Bug Agent",
            "bug_agent_time",
            "bug_agent_retries"
        ),
        (
            "🔒 Security Agent",
            "security_agent_time",
            "security_agent_retries"
        ),
        (
            "⚙️ Quality Agent",
            "quality_agent_time",
            "quality_agent_retries"
        )
    ]

    for name, time_key, retry_key in agent_metrics:

        print(f"\n{name}")

        print(
            "Execution Time:",
            result.get(time_key, 0),
            "seconds"
        )

        print(
            "Retry Attempts:",
            result.get(retry_key, 0)
        )

    print("\n-----------------------------------------------")

    print(
        "⏱️ Total Workflow Execution:",
        result["total_execution_time"],
        "seconds"
    )

    print("===============================================\n")

    # =================================================
    # ERROR SUMMARY
    # =================================================

    print("\n========== ERROR SUMMARY ==========")

    if result.get("errors"):

        for error in result["errors"]:
            print("❌", error)

    else:

        print("✅ No errors reported.")

    # =================================================
    # FINAL REVIEW REPORT
    # =================================================

    print("\n========== FINAL REVIEW REPORT ==========")

    print(
        result.get(
            "final_report",
            "Final report was not generated."
        )
    )

    print("\n========== EXECUTION COMPLETED ==========\n")
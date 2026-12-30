import time

from agents.bug_agent import bug_detection_agent
from agents.security_agent import security_analysis_agent
from agents.quality_agent import quality_analysis_agent

from graph.processor import deduplicate_findings, rank_findings


# =====================================================
# BUG DETECTION AGENT
# =====================================================

def run_bug_agent(state):
    """Execute Bug Agent with retry and execution-time tracking."""

    print("\n🐛 Bug Detection Agent running...")

    start_time = time.perf_counter()

    try:
        result, retries = execute_with_retry(
            bug_detection_agent,
            state["code"],
            "Bug Agent"
        )

        execution_time = round(
            time.perf_counter() - start_time, 3
        )

        return {
            "bug_findings": [
                finding.model_dump()
                for finding in result.findings
            ],
            "bug_agent_status": "COMPLETED",
            "bug_agent_time": execution_time,
            "bug_agent_retries": retries
        }

    except Exception as e:

        execution_time = round(
            time.perf_counter() - start_time, 3
        )

        return {
            "bug_findings": [],
            "bug_agent_status": "FAILED",
            "bug_agent_time": execution_time,
            "bug_agent_retries": 2,
            "errors": [f"Bug Agent failed: {str(e)}"]
        }
# =====================================================
# SECURITY ANALYSIS AGENT
# =====================================================

def run_security_agent(state):
    """Execute Security Agent with retry and execution-time tracking."""

    print("\n🔒 Security Analysis Agent running...")

    start_time = time.perf_counter()

    try:
        result, retries = execute_with_retry(
            security_analysis_agent,
            state["code"],
            "Security Agent"
        )

        execution_time = round(
            time.perf_counter() - start_time, 3
        )

        return {
            "security_findings": [
                finding.model_dump()
                for finding in result.findings
            ],
            "security_agent_status": "COMPLETED",
            "security_agent_time": execution_time,
            "security_agent_retries": retries
        }

    except Exception as e:

        execution_time = round(
            time.perf_counter() - start_time, 3
        )

        return {
            "security_findings": [],
            "security_agent_status": "FAILED",
            "security_agent_time": execution_time,
            "security_agent_retries": 2,
            "errors": [f"Security Agent failed: {str(e)}"]
        }
# =====================================================
# CODE QUALITY AGENT
# =====================================================

def run_quality_agent(state):
    """Execute Quality Agent with retry and execution-time tracking."""

    print("\n⚙️ Code Quality Agent running...")

    start_time = time.perf_counter()

    try:
        result, retries = execute_with_retry(
            quality_analysis_agent,
            state["code"],
            "Quality Agent"
        )

        execution_time = round(
            time.perf_counter() - start_time, 3
        )

        return {
            "quality_findings": [
                finding.model_dump()
                for finding in result.findings
            ],
            "quality_agent_status": "COMPLETED",
            "quality_agent_time": execution_time,
            "quality_agent_retries": retries
        }

    except Exception as e:

        execution_time = round(
            time.perf_counter() - start_time, 3
        )

        return {
            "quality_findings": [],
            "quality_agent_status": "FAILED",
            "quality_agent_time": execution_time,
            "quality_agent_retries": 2,
            "errors": [f"Quality Agent failed: {str(e)}"]
        }
# =====================================================
# MERGE AND DEDUPLICATE FINDINGS
# =====================================================

def merge_findings(state):
    """Merge, deduplicate and rank findings."""

    print("\n🔄 Merging findings from all agents...")

    all_findings = []

    # Collect bug findings
    for finding in state["bug_findings"]:
        all_findings.append({
            **finding,
            "agent": "Bug Detection"
        })

    # Collect security findings
    for finding in state["security_findings"]:
        all_findings.append({
            **finding,
            "agent": "Security Analysis"
        })

    # Collect quality findings
    for finding in state["quality_findings"]:
        all_findings.append({
            **finding,
            "agent": "Code Quality"
        })

    original_count = len(all_findings)

    # Step 1: Semantic deduplication
    unique_findings = deduplicate_findings(all_findings)

    # Step 2: Severity ranking
    ranked_findings = rank_findings(unique_findings)

    print(f"\nOriginal findings: {original_count}")
    print(f"Unique findings: {len(unique_findings)}")
    print(f"Duplicates removed: {original_count - len(unique_findings)}")

    print("\n📊 SEVERITY RANKING:")

    for index, finding in enumerate(ranked_findings, start=1):

        detected_by = finding.get(
            "agents",
            [finding.get("agent", "Unknown")]
        )

        print(
            f"{index}. [{finding['severity']}] "
            f"{finding['issue']} "
            f"(Agents: {', '.join(detected_by)})"
        )

    return {
        "all_findings": ranked_findings,
        "agent_status": {
            "bug_agent": state.get("bug_agent_status", "UNKNOWN"),
            "security_agent": state.get("security_agent_status", "UNKNOWN"),
            "quality_agent": state.get("quality_agent_status", "UNKNOWN"),
            "merge": "COMPLETED",
            "report": "PENDING"
        }
    }


# =====================================================
# FINAL REPORT GENERATION
# =====================================================

def generate_final_report(state):
    """Generate a consolidated code review report."""

    print("\n📝 Generating final review report...")

    findings = state["all_findings"]

    severity_counts = {
        "CRITICAL": 0,
        "HIGH": 0,
        "MEDIUM": 0,
        "LOW": 0
    }

    for finding in findings:

        severity = finding["severity"].upper()

        if severity in severity_counts:
            severity_counts[severity] += 1

    # Agent execution information
    agent_details = [
        (
            "Bug Agent",
            state.get("bug_agent_status", "UNKNOWN"),
            state.get("bug_agent_time", 0),
            state.get("bug_agent_retries", 0)
        ),
        (
            "Security Agent",
            state.get("security_agent_status", "UNKNOWN"),
            state.get("security_agent_time", 0),
            state.get("security_agent_retries", 0)
        ),
        (
            "Quality Agent",
            state.get("quality_agent_status", "UNKNOWN"),
            state.get("quality_agent_time", 0),
            state.get("quality_agent_retries", 0)
        )
    ]

    report = f"""
========================================
          CODESENTINEL AI
        CODE REVIEW REPORT
========================================

TOTAL FINDINGS: {len(findings)}

SEVERITY SUMMARY
----------------
CRITICAL : {severity_counts['CRITICAL']}
HIGH     : {severity_counts['HIGH']}
MEDIUM   : {severity_counts['MEDIUM']}
LOW      : {severity_counts['LOW']}

AGENT EXECUTION MONITORING
--------------------------
"""

    for name, status, execution_time, retries in agent_details:

        report += f"""
{name}
Status          : {status}
Execution Time  : {execution_time} seconds
Retry Attempts  : {retries}
"""

    report += """

DETAILED FINDINGS
-----------------
"""

    # Add detailed findings
    for index, finding in enumerate(findings, start=1):

        detected_by = finding.get(
            "agents",
            [finding.get("agent", "Unknown")]
        )

        report += f"""
{index}. {finding['issue']}

Severity       : {finding['severity']}
Detected By    : {', '.join(detected_by)}
Line           : {finding.get('line_number', 'N/A')}

Description:
{finding['description']}

Recommendation:
{finding['recommendation']}

----------------------------------------
"""

    report += "\nEND OF CODE REVIEW REPORT"

    print("✅ Final report generated successfully!")

    return {
        "final_report": report,
        "agent_status": {
            **state.get("agent_status", {}),
            "report": "COMPLETED"
        },
        "processing_status": "COMPLETED"
    }
def execute_with_retry(agent_function, code, agent_name, max_attempts=3):
    """
    Execute an AI agent with automatic retry support.
    """

    last_error = None

    for attempt in range(1, max_attempts + 1):

        try:
            print(
                f"\n{agent_name}: Attempt "
                f"{attempt}/{max_attempts}"
            )

            result = agent_function(code)

            print(f"✅ {agent_name} succeeded!")

            return result, attempt - 1

        except Exception as e:

            last_error = e

            print(
                f"❌ {agent_name} failed on attempt "
                f"{attempt}: {str(e)}"
            )

            if attempt < max_attempts:
                print(f"🔄 Retrying {agent_name}...")

    raise last_error
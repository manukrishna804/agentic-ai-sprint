import streamlit as st
from components.editor import render_editor


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="CodeSentinel AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# SESSION STATE
# =====================================================

if "current_page" not in st.session_state:
    st.session_state["current_page"] = "Dashboard"

if "review_result" not in st.session_state:
    st.session_state["review_result"] = None


# =====================================================
# NAVIGATION CALLBACK
# =====================================================

def navigate_to_review():
    st.session_state["current_page"] = "Code Review"


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #e2e8f0;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #60a5fa;
    margin-bottom: 0;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
    margin-top: 5px;
}

.metric-card {
    background-color: #172033;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #263449;
    text-align: center;
}

.metric-value {
    font-size: 30px;
    font-weight: bold;
    color: #60a5fa;
}

.metric-label {
    color: #94a3b8;
    font-size: 14px;
}

.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #e2e8f0;
    margin-top: 20px;
}

.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: 600;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR
# =====================================================

PAGES = [
    "Dashboard",
    "Code Review",
    "Agent Monitoring",
    "Findings",
    "Performance Analytics",
    "Review Reports"
]

with st.sidebar:

    st.markdown("## 🛡️ CodeSentinel AI")

    st.caption("Intelligent Multi-Agent Code Review")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Select Page",
        PAGES,
        key="current_page",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### System Status")

    st.success("Application Ready")

    st.caption("Powered by LangGraph + Groq")


# =====================================================
# PAGE ROUTING
# =====================================================

# -----------------------------------------------------
# DASHBOARD
# -----------------------------------------------------

if page == "Dashboard":

    st.markdown(
        '<p class="main-title">🛡️ CodeSentinel AI</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">AI-powered multi-agent code review and security analysis platform</p>',
        unsafe_allow_html=True
    )

    st.divider()

    # Dashboard metrics
    st.markdown(
        '<p class="section-title">Overview</p>',
        unsafe_allow_html=True
    )

    result = st.session_state.get("review_result")

    total_reviews = 1 if result else 0
    total_findings = result["total_findings"] if result else 0

    critical_findings = (
        result["severity_counts"]["CRITICAL"] if result else 0
    )

    avg_execution = (
        f'{result["total_execution_time"]}s' if result else "0s"
    )

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        (col1, "Total Reviews", total_reviews),
        (col2, "Issues Detected", total_findings),
        (col3, "Critical Issues", critical_findings),
        (col4, "Execution Time", avg_execution)
    ]

    for column, label, value in metrics:

        with column:

            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-value">{value}</div>
                    <div class="metric-label">{label}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    # Agent overview
    st.markdown(
        '<p class="section-title">Multi-Agent Architecture</p>',
        unsafe_allow_html=True
    )

    agent1, agent2, agent3 = st.columns(3)

    agent_status = (
        result.get("agent_status", {}) if result else {}
    )

    with agent1:

        st.markdown("### 🐛 Bug Detection Agent")
        st.write(
            "Identifies logical errors, runtime bugs "
            "and incorrect program behaviour."
        )

        if result:
            st.success(agent_status.get("bug_agent", "UNKNOWN"))
        else:
            st.info("Waiting for execution")

    with agent2:

        st.markdown("### 🔒 Security Analysis Agent")
        st.write(
            "Detects SQL injection, exposed credentials "
            "and security vulnerabilities."
        )

        if result:
            st.success(agent_status.get("security_agent", "UNKNOWN"))
        else:
            st.info("Waiting for execution")

    with agent3:

        st.markdown("### ⚙️ Code Quality Agent")
        st.write(
            "Analyses maintainability, complexity "
            "and inefficient coding practices."
        )

        if result:
            st.success(agent_status.get("quality_agent", "UNKNOWN"))
        else:
            st.info("Waiting for execution")

    # Quick start
    st.divider()

    st.markdown(
        '<p class="section-title">Get Started</p>',
        unsafe_allow_html=True
    )

    st.write(
        "Start a new code review to identify bugs, "
        "security vulnerabilities and code quality issues."
    )

    st.button(
        "🚀 Start New Code Review",
        use_container_width=True,
        on_click=navigate_to_review
    )


# -----------------------------------------------------
# CODE REVIEW
# -----------------------------------------------------

elif page == "Code Review":

    render_editor()


# -----------------------------------------------------
# AGENT MONITORING
# -----------------------------------------------------

elif page == "Agent Monitoring":

    st.markdown(
        '<p class="main-title">🤖 Agent Monitoring</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Monitor individual AI agent execution and performance</p>',
        unsafe_allow_html=True
    )

    st.divider()

    result = st.session_state.get("review_result")

    if result:

        metrics = result["agent_metrics"]

        agents = [
            ("🐛 Bug Detection Agent", "bug_agent"),
            ("🔒 Security Analysis Agent", "security_agent"),
            ("⚙️ Code Quality Agent", "quality_agent")
        ]

        columns = st.columns(3)

        for column, (name, key) in zip(columns, agents):

            with column:

                data = metrics[key]

                st.markdown(f"### {name}")

                st.success(
                    result["agent_status"].get(key, "UNKNOWN")
                )

                st.metric(
                    "Execution Time",
                    f'{data["execution_time"]:.3f}s'
                )

                st.metric(
                    "Retry Attempts",
                    data["retries"]
                )

    else:

        st.info("Run a code review to view agent execution metrics.")


# -----------------------------------------------------
# FINDINGS
# -----------------------------------------------------

elif page == "Findings":

    st.markdown(
        '<p class="main-title">🔍 Code Findings</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Detected bugs, vulnerabilities and quality issues</p>',
        unsafe_allow_html=True
    )

    st.divider()

    result = st.session_state.get("review_result")

    if result:

        for index, finding in enumerate(
            result["findings"],
            start=1
        ):

            with st.expander(
                f'{index}. [{finding["severity"]}] {finding["issue"]}'
            ):

                st.write("**Description:**")
                st.write(finding["description"])

                st.write("**Recommendation:**")
                st.write(finding["recommendation"])

                st.write(
                    "**Line:**",
                    finding.get("line_number", "Not specified")
                )

                st.write(
                    "**Detected By:**",
                    ", ".join(
                        finding.get(
                            "agents",
                            [finding.get("agent", "Unknown")]
                        )
                    )
                )

    else:

        st.info("No findings available. Run a code review first.")


# -----------------------------------------------------
# PERFORMANCE ANALYTICS
# -----------------------------------------------------

elif page == "Performance Analytics":

    st.markdown(
        '<p class="main-title">📊 Performance Analytics</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Analyze execution time and agent performance</p>',
        unsafe_allow_html=True
    )

    st.divider()

    result = st.session_state.get("review_result")

    if result:

        st.metric(
            "Total Workflow Execution",
            f'{result["total_execution_time"]} seconds'
        )

        metrics = result["agent_metrics"]

        st.markdown("### Agent Execution Time")

        for name, data in metrics.items():

            st.write(name.replace("_", " ").title())

            st.progress(
                min(data["execution_time"] / max(
                    result["total_execution_time"], 0.001
                ), 1.0)
            )

            st.caption(
                f'Execution: {data["execution_time"]:.3f}s | '
                f'Retries: {data["retries"]}'
            )

    else:

        st.info("Run a code review to generate performance analytics.")


# -----------------------------------------------------
# REVIEW REPORTS
# -----------------------------------------------------

elif page == "Review Reports":

    st.markdown(
        '<p class="main-title">📄 Review Reports</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Consolidated AI code review reports</p>',
        unsafe_allow_html=True
    )

    st.divider()

    result = st.session_state.get("review_result")

    if result:

        st.markdown("### Final Review Report")

        st.text_area(
            "Report",
            value=result["final_report"],
            height=500
        )

        st.download_button(
            "⬇️ Download Review Report",
            data=result["final_report"],
            file_name="codesentinel_review_report.txt",
            mime="text/plain",
            use_container_width=True
        )

    else:

        st.info("No reports available. Run a code review first.")
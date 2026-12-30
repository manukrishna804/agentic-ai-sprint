import streamlit as st
import requests


API_URL = "http://localhost:8000/api/review"


def render_editor():

    st.markdown("## 💻 Code Review Workspace")

    st.caption(
        "Submit your source code for intelligent multi-agent analysis."
    )

    # Language selection
    language = st.selectbox(
        "Programming Language",
        ["Python", "JavaScript", "Java", "C++", "SQL"]
    )

    # File upload
    uploaded_file = st.file_uploader(
        "Upload Source Code",
        type=["py", "js", "java", "cpp", "sql", "txt"]
    )

    default_code = '''import os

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
'''

    if uploaded_file is not None:
        code = uploaded_file.getvalue().decode("utf-8")
    else:
        code = default_code

    st.markdown("### Source Code")

    edited_code = st.text_area(
        "Code Editor",
        value=code,
        height=400,
        label_visibility="collapsed"
    )

    # Code information
    col1, col2, col3 = st.columns(3)

    col1.metric("Lines of Code", len(edited_code.splitlines()))
    col2.metric("Characters", len(edited_code))
    col3.metric("Language", language)

    st.divider()

    # Submit code for analysis
    if st.button(
        "🚀 Analyze Code",
        use_container_width=True
    ):

        if not edited_code.strip():

            st.warning("Please enter or upload source code.")

        else:

            try:

                with st.spinner(
                    "🤖 AI Agents are analysing your code..."
                ):

                    response = requests.post(
                        API_URL,
                        json={
                            "code": edited_code,
                            "language": language
                        },
                        timeout=300
                    )

                if response.status_code == 200:

                    result = response.json()

                    st.session_state["review_result"] = result

                    st.success("Code analysis completed successfully!")

                    st.info(
                        f"Detected {result['total_findings']} unique findings "
                        f"in {result['total_execution_time']} seconds."
                    )

                    st.markdown("### Severity Overview")

                    severity = result["severity_counts"]

                    c1, c2, c3, c4 = st.columns(4)

                    c1.metric("Critical", severity["CRITICAL"])
                    c2.metric("High", severity["HIGH"])
                    c3.metric("Medium", severity["MEDIUM"])
                    c4.metric("Low", severity["LOW"])

                    st.markdown("### 🤖 Agent Execution")

                    for agent, status in result["agent_status"].items():

                        st.write(
                            f"**{agent.replace('_', ' ').title()}:** {status}"
                        )

                    st.markdown("### 🔍 Detected Findings")

                    for index, finding in enumerate(
                        result["findings"],
                        start=1
                    ):

                        with st.expander(
                            f"{index}. [{finding['severity']}] "
                            f"{finding['issue']}"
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

                    st.markdown("### 📄 Final Review Report")

                    st.text_area(
                        "Review Report",
                        value=result["final_report"],
                        height=400
                    )

                else:

                    st.error(
                        f"Backend Error ({response.status_code}): "
                        f"{response.text}"
                    )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to FastAPI. "
                    "Make sure the backend server is running on port 8000."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "Analysis timed out. Please try again."
                )

            except Exception as e:

                st.error(f"Unexpected error: {str(e)}")
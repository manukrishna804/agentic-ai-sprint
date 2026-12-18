
import streamlit as st
from crew.career_crew import crew


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Career Analyzer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main-title {
    font-size: 42px;
    font-weight: 800;
    text-align: center;
    color: #8B7CFF;
}

.subtitle {
    text-align: center;
    font-size: 17px;
    color: #A0A0A0;
    margin-bottom: 30px;
}

.section-title {
    font-size: 25px;
    font-weight: 700;
}

.stButton > button {
    width: 100%;
    background-color: #6254E7;
    color: white;
    border-radius: 10px;
    height: 48px;
    font-size: 17px;
    font-weight: 600;
    border: none;
}

.stButton > button:hover {
    background-color: #493BC5;
    color: white;
}

.report-container {
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #444;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🤖 AI Career Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Analyze job requirements, evaluate your skills, '
    'and get personalized career recommendations.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# 4. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🤖 AI Career Analyzer")

    st.write("""
    An AI-powered career analysis application
    built using a multi-agent architecture.

    **Our AI agents:**

    1. Job Description Analyst
    2. Candidate Skill Matcher
    3. Career Recommendation Advisor
    """)

    st.divider()

    st.subheader("Technology Stack")

    st.write("""
    - Python
    - Streamlit
    - CrewAI
    - Groq LLM
    """)

    st.divider()

    st.caption("30-Day Agentic AI Placement Sprint")


# ==========================================
# 5. INPUT SECTION
# ==========================================

st.markdown(
    '<div class="section-title">📋 Enter Your Details</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


with col1:

    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the complete job description",
        height=350,
        placeholder="",
        key="job_description"
    )


with col2:

    st.subheader("👨‍🎓 Candidate Profile")

    candidate_profile = st.text_area(
        "Enter your candidate profile",
        height=350,
        placeholder="",
        key="candidate_profile"
    )


# ==========================================
# 6. ANALYZE BUTTON
# ==========================================

st.divider()

analyze_button = st.button(
    "🚀 Analyze My Profile",
    use_container_width=True
)


# ==========================================
# 7. CREW EXECUTION
# ==========================================

if analyze_button:

    if not job_description.strip():

        st.error("Please enter a job description.")

    elif not candidate_profile.strip():

        st.error("Please enter your candidate profile.")

    else:

        st.session_state.pop("career_report", None)

        try:

            with st.spinner(
                "🤖 AI agents are analyzing your profile..."
            ):

                result = crew.kickoff(

                    inputs={

                        "job_description": job_description,

                        "candidate_profile": candidate_profile

                    }

                )

                st.session_state["career_report"] = result.raw

            st.success("✅ Career analysis completed successfully!")

        except Exception as e:

            st.error(f"An error occurred: {str(e)}")


# ==========================================
# 8. DISPLAY REPORT
# ==========================================

if st.session_state.get("career_report"):

    st.divider()

    st.header("📊 Your Career Analysis Report")

    report = st.session_state["career_report"]

    with st.container(border=True):

        st.markdown(report)

    # --------------------------------------
    # DOWNLOAD REPORT
    # --------------------------------------

    st.divider()

    st.download_button(

        label="📥 Download Career Report",

        data=report,

        file_name="career_analysis_report.md",

        mime="text/markdown",

        use_container_width=True

    )


# ==========================================
# 9. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray;">
        Built with ❤️ using Streamlit, CrewAI and Groq
        <br>
        30-Day Agentic AI Placement Sprint
    </div>
    """,
    unsafe_allow_html=True
)

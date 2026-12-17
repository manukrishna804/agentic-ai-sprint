import streamlit as st
import sys
from pathlib import Path

# ==========================================
# 1. Configure Project Path
# ==========================================

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


# ==========================================
# 2. Import Project Modules
# ==========================================

from src.graph import careerforge_graph
from src.tools.pdf_extractor import extract_resume_text


# ==========================================
# 3. Page Configuration
# ==========================================

st.set_page_config(
    page_title="CareerForge AI",
    page_icon="🚀",
    layout="wide"
)


# ==========================================
# 4. Custom Styling
# ==========================================

st.markdown("""
<style>

.main-title {
    font-size: 42px;
    font-weight: bold;
    color: #4F46E5;
}

.subtitle {
    font-size: 18px;
    color: #64748b;
}

.stButton > button {
    width: 100%;
    background-color: #4F46E5;
    color: white;
    font-weight: bold;
    border-radius: 8px;
    height: 45px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. Application Header
# ==========================================

st.markdown(
    '<div class="main-title">🚀 CareerForge AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your AI-powered career intelligence assistant</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# 6. Sidebar
# ==========================================

with st.sidebar:

    st.title("CareerForge AI")

    st.write("Multi-Agent Career Intelligence System")

    st.divider()

    st.subheader("AI Agents")

    st.write("🔍 Job Analyst")
    st.write("📄 Resume Analyzer")
    st.write("🎯 Skill Gap Analyst")
    st.write("💡 Interview Preparation")
    st.write("✍️ Application Writer")

    st.divider()

    st.caption("Built using Python, LangGraph, Groq and Streamlit")


# ==========================================
# 7. User Input Section
# ==========================================

st.header("📋 Analyze Your Career Profile")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Upload your resume in PDF format",
        type=["pdf"]
    )

with col2:

    st.subheader("Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=200,
        placeholder="Paste the complete job description..."
    )


# ==========================================
# 8. Analyze Button
# ==========================================

if st.button("🚀 Analyze My Career Profile"):

    if uploaded_file is None:

        st.error("Please upload your resume PDF.")

    elif not job_description.strip():

        st.error("Please enter a job description.")

    else:

        try:

            with st.spinner("Extracting resume information..."):

                # Save uploaded PDF temporarily
                temp_pdf = ROOT_DIR / "data" / "uploaded_resume.pdf"

                temp_pdf.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

                temp_pdf.write_bytes(uploaded_file.getvalue())

                # Extract PDF text
                resume_text = extract_resume_text(
                    str(temp_pdf)
                )


            with st.spinner("CareerForge AI agents are working..."):

                initial_state = {

                    "job_description": job_description,

                    "resume_text": resume_text

                }

                # Execute complete LangGraph workflow
                result = careerforge_graph.invoke(initial_state)

                # Store results
                st.session_state["careerforge_result"] = result

            st.success("Career analysis completed successfully!")

        except Exception as e:

            st.error(f"An error occurred: {str(e)}")


# ==========================================
# 9. Display Results
# ==========================================

if "careerforge_result" in st.session_state:

    result = st.session_state["careerforge_result"]

    st.divider()

    st.header("📊 Career Analysis Results")


    # --------------------------------------
    # Job Analysis
    # --------------------------------------

    with st.expander("🔍 Job Analysis", expanded=True):

        st.json(result["job_analysis"])


    # --------------------------------------
    # Resume Analysis
    # --------------------------------------

    with st.expander("📄 Resume Analysis"):

        st.json(result["resume_analysis"])


    # --------------------------------------
    # Skill Gap Analysis
    # --------------------------------------

    with st.expander("🎯 Skill Gap Analysis"):

        gap = result["skill_gap_analysis"]

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("✅ Matching Skills")

            for skill in gap.get("matching_skills", []):
                st.write(f"• {skill}")

            st.subheader("➕ Additional Skills")

            for skill in gap.get("additional_skills", []):
                st.write(f"• {skill}")

        with col2:

            st.subheader("❌ Missing Skills")

            for skill in gap.get("missing_skills", []):
                st.write(f"• {skill}")

        st.subheader("💡 Recommendations")

        for recommendation in gap.get("skill_recommendations", []):
            st.write(f"• {recommendation}")

        st.write(gap.get("overall_assessment", ""))


    # --------------------------------------
    # Interview Preparation
    # --------------------------------------

    with st.expander("💡 Interview Preparation"):

        questions = result["interview_questions"]

        for category, items in questions.items():

            st.subheader(category.replace("_", " ").title())

            for index, question in enumerate(items, 1):

                st.write(f"{index}. {question}")


    # --------------------------------------
    # Application Materials
    # --------------------------------------

    with st.expander("✍️ Application Materials"):

        materials = result["application_materials"]

        st.subheader("Cover Letter")

        st.text_area(
            "Generated Cover Letter",
            materials["cover_letter"],
            height=350
        )

        st.subheader("Application Email")

        st.text_area(
            "Generated Email",
            materials["application_email"],
            height=300
        )

        st.subheader("Resume Improvement Suggestions")

        for index, suggestion in enumerate(
            materials["resume_improvements"], 1
        ):

            st.write(f"{index}. {suggestion}")


    st.success("CareerForge AI analysis is complete! 🎉")
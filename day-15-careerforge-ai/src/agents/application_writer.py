from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from typing import List

load_dotenv()


# ==========================================
# 1. Structured Output Schema
# ==========================================

class ApplicationMaterials(BaseModel):

    cover_letter: str = Field(
        description="Professional personalized job application cover letter"
    )

    application_email: str = Field(
        description="Professional email for applying to the job"
    )

    resume_improvements: List[str] = Field(
        description="Suggestions to improve the candidate's resume for this job"
    )


# ==========================================
# 2. Initialize Groq LLM
# ==========================================

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)

structured_llm = llm.with_structured_output(
    ApplicationMaterials
)


# ==========================================
# 3. Application Writer Prompt
# ==========================================

prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert career advisor and professional
        job application writer.

        Your task is to generate personalized application
        materials using the candidate's resume and job description.

        Generate the following:

        1. COVER LETTER:
        - Write a professional cover letter.
        - Highlight relevant technical skills.
        - Mention relevant academic achievements and projects.
        - Explain why the candidate is suitable for the role.
        - Keep it concise and impactful.

        2. APPLICATION EMAIL:
        - Write a professional job application email.
        - Include a suitable subject line.
        - Introduce the candidate briefly.
        - Highlight relevant skills.
        - Mention the attached resume.
        - End professionally.

        3. RESUME IMPROVEMENTS:
        - Suggest specific improvements.
        - Identify missing job-related skills.
        - Recommend improvements to project descriptions.
        - Suggest relevant keywords from the job description.

        STRICT RULES:
        - Never invent experience or achievements.
        - Never invent project details.
        - Use only information provided in the resume.
        - Maintain a professional tone.
        - Make the application specific to the job.
        """
    ),

    (
        "human",
        """
        JOB ANALYSIS:
        {job_analysis}

        RESUME ANALYSIS:
        {resume_analysis}

        SKILL GAP ANALYSIS:
        {skill_gap_analysis}

        Generate personalized application materials.
        """
    )

])


# ==========================================
# 4. Processing Chain
# ==========================================

application_chain = prompt | structured_llm


# ==========================================
# 5. Application Writer Agent
# ==========================================

def application_writer_agent(state):

    print("\n[Application Writer Agent] Generating application materials...")

    result = application_chain.invoke({

        "job_analysis": str(state["job_analysis"]),

        "resume_analysis": str(state["resume_analysis"]),

        "skill_gap_analysis": str(state["skill_gap_analysis"])

    })

    print("[Application Writer Agent] Materials generated!")

    return {
        "application_materials": result.model_dump()
    }
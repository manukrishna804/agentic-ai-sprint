from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from typing import List

load_dotenv()


# Structured output schema
class SkillGapAnalysis(BaseModel):

    matching_skills: List[str] = Field(
        description="Skills present in both resume and job requirements"
    )

    missing_skills: List[str] = Field(
        description="Required skills absent from the resume"
    )

    additional_skills: List[str] = Field(
        description="Useful candidate skills not explicitly required by the job"
    )

    skill_recommendations: List[str] = Field(
        description="Recommendations for improving missing skills"
    )

    overall_assessment: str = Field(
        description="Overall assessment of candidate suitability"
    )


# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

structured_llm = llm.with_structured_output(
    SkillGapAnalysis
)


# Prompt
prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert Technical Recruiter and Skill Gap Analyst.

        Compare the candidate's resume against the job requirements.

        Identify:

        1. Matching skills
        2. Missing required skills
        3. Additional skills
        4. Recommendations for improving missing skills
        5. Overall candidate assessment

        Important rules:

        - Only consider the provided information.
        - Do not assume a candidate knows a skill unless it appears
          in their resume.
        - Do not invent qualifications or experience.
        - Consider equivalent technologies carefully.
        - Distinguish required skills from preferred skills.
        - Be realistic and objective.
        """
    ),

    (
        "human",
        """
        JOB REQUIREMENTS:

        {job_analysis}

        CANDIDATE RESUME:

        {resume_analysis}

        Perform the skill gap analysis.
        """
    )

])


# Processing chain
skill_gap_chain = prompt | structured_llm


# Agent function
def skill_gap_agent(state):

    print("\n[Skill Gap Agent] Comparing job and resume...")

    job_analysis = state["job_analysis"]

    resume_analysis = state["resume_analysis"]

    result = skill_gap_chain.invoke({

        "job_analysis": str(job_analysis),

        "resume_analysis": str(resume_analysis)

    })

    print("[Skill Gap Agent] Analysis completed!")

    return {
        "skill_gap_analysis": result.model_dump()
    }
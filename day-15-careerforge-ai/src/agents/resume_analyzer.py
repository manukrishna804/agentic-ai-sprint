from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from typing import List

load_dotenv()


# Structured output schema
class ResumeAnalysis(BaseModel):

    candidate_name: str = Field(
        description="Candidate's full name"
    )

    email: str = Field(
        description="Candidate's email"
    )

    education: List[str] = Field(
        description="Educational qualifications"
    )

    technical_skills: List[str] = Field(
        description="Technical skills"
    )

    soft_skills: List[str] = Field(
        description="Soft skills"
    )

    projects: List[str] = Field(
        description="Projects and their descriptions"
    )

    experience: List[str] = Field(
        description="Internships and work experience"
    )

    achievements: List[str] = Field(
        description="Academic and professional achievements"
    )


# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

structured_llm = llm.with_structured_output(
    ResumeAnalysis
)


# Prompt
prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert Resume Analyzer.

        Analyze the provided resume carefully.

        Extract:
        - Candidate name
        - Email
        - Education
        - Technical skills
        - Soft skills
        - Projects
        - Experience
        - Achievements

        Important rules:
        1. Do not invent information.
        2. Only extract information present in the resume.
        3. Preserve project names and technical details.
        4. If information is unavailable, return 'Not specified'
           or an empty list as appropriate.
        """
    ),

    (
        "human",
        "Analyze this resume:\n{resume_text}"
    )

])


# Processing chain
resume_analysis_chain = prompt | structured_llm


# Agent function
def resume_analyzer_agent(state):

    print("\n[Resume Analyzer] Analyzing resume...")

    resume_text = state["resume_text"]

    result = resume_analysis_chain.invoke({
        "resume_text": resume_text
    })

    print("[Resume Analyzer] Analysis completed!")

    return {
        "resume_analysis": result.model_dump()
    }
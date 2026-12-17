from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from typing import List
import os

load_dotenv()


# 1. Define structured output
class JobAnalysis(BaseModel):

    job_title: str = Field(description="Job role")

    experience: str = Field(description="Required experience")

    technical_skills: List[str] = Field(
        description="Required technical skills"
    )

    soft_skills: List[str] = Field(
        description="Required soft skills"
    )

    responsibilities: List[str] = Field(
        description="Main job responsibilities"
    )

    qualifications: List[str] = Field(
        description="Required educational qualifications"
    )


# 2. Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# 3. Enable structured output
structured_llm = llm.with_structured_output(JobAnalysis)


# 4. Define prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert Job Description Analyst.

        Analyze the given job description.

        Extract:
        - Job title
        - Required experience
        - Technical skills
        - Soft skills
        - Responsibilities
        - Educational qualifications

        Do not invent information.
        If information is unavailable, mention 'Not specified'.
        """
    ),
    (
        "human",
        "Analyze this job description:\n{job_description}"
    )
])


# 5. Create processing chain
job_analysis_chain = prompt | structured_llm


# 6. Agent function
def job_analyst_agent(state):

    print("\n[Job Analyst] Analyzing job description...")

    job_description = state["job_description"]

    result = job_analysis_chain.invoke({
        "job_description": job_description
    })

    print("[Job Analyst] Analysis completed!")

    return {
        "job_analysis": result.model_dump()
    }
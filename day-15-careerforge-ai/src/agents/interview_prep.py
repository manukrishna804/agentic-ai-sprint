from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from typing import List

load_dotenv()


# ==========================================
# 1. Structured Output Schema
# ==========================================

class InterviewQuestions(BaseModel):

    technical_questions: List[str] = Field(
        description="Five technical interview questions related to the job"
    )

    coding_questions: List[str] = Field(
        description="Five Python, DSA and SQL coding questions"
    )

    project_questions: List[str] = Field(
        description="Five questions based on the candidate's actual projects"
    )

    hr_questions: List[str] = Field(
        description="Five HR and behavioral interview questions"
    )


# ==========================================
# 2. Initialize Groq LLM
# ==========================================

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)

structured_llm = llm.with_structured_output(
    InterviewQuestions
)


# ==========================================
# 3. Interview Preparation Prompt
# ==========================================

prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an experienced technical interviewer
        specializing in software engineering recruitment.

        Your task is to generate personalized interview questions
        using the candidate's resume and job requirements.

        Generate EXACTLY 5 questions for each category.

        CATEGORY 1: TECHNICAL QUESTIONS
        - Focus on technologies required by the job.
        - Test the candidate's practical understanding.
        - Include questions about relevant concepts and tools.

        CATEGORY 2: CODING QUESTIONS
        - Focus on Python programming.
        - Include Data Structures and Algorithms.
        - Include SQL questions when relevant.
        - Include problem-solving questions.

        CATEGORY 3: PROJECT QUESTIONS
        - Ask questions based ONLY on projects explicitly
          mentioned in the candidate's resume.
        - Ask about actual technologies mentioned in the resume.
        - Ask about architecture, implementation and challenges
          without assuming unknown details.
        - Never invent project features or technologies.
        - If implementation details are unknown, ask open-ended
          questions.

        CATEGORY 4: HR QUESTIONS
        - Ask behavioral and situational questions.
        - Include teamwork, leadership and problem-solving.
        - Include career goals and motivation.

        STRICT RULES:
        - Never invent candidate experience.
        - Never assume the candidate used a technology unless
          it appears in the resume.
        - Never invent specific bugs, achievements or challenges.
        - Questions must be relevant to the job description.
        - Avoid repetitive and overly generic questions.
        - Maintain a realistic placement interview difficulty.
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

        Generate personalized interview questions for this candidate.
        """
    )

])


# ==========================================
# 4. Create Processing Chain
# ==========================================

interview_chain = prompt | structured_llm


# ==========================================
# 5. Interview Preparation Agent
# ==========================================

def interview_prep_agent(state):

    print("\n[Interview Agent] Generating interview questions...")

    result = interview_chain.invoke({

        "job_analysis": str(state["job_analysis"]),

        "resume_analysis": str(state["resume_analysis"]),

        "skill_gap_analysis": str(state["skill_gap_analysis"])

    })

    print("[Interview Agent] Questions generated!")

    return {
        "interview_questions": result.model_dump()
    }
from typing import TypedDict


class CareerForgeState(TypedDict, total=False):

    # User Inputs
    job_description: str
    resume_text: str

    # Agent Outputs
    job_analysis: dict
    resume_analysis: dict

    # Analysis
    skill_gap_analysis: dict

    # Generated Materials
    interview_questions: dict
    application_materials: dict

    # Final Output
    final_report: dict
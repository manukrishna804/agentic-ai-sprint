from crewai import Crew, Process

from agents.career_agents import (
    job_analyst,
    skill_matcher,
    career_advisor
)

from tasks.career_tasks import (
    analysis_task,
    matching_task,
    career_task
)


# ==========================================
# CREATE CAREER ANALYSIS CREW
# ==========================================

crew = Crew(

    agents=[
        job_analyst,
        skill_matcher,
        career_advisor
    ],

    tasks=[
        analysis_task,
        matching_task,
        career_task
    ],

    process=Process.sequential,

    verbose=True
)
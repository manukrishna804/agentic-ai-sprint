from langgraph.graph import StateGraph, START, END

from src.state import CareerForgeState

from src.agents.job_analyst import job_analyst_agent
from src.agents.resume_analyzer import resume_analyzer_agent
from src.agents.skill_gap import skill_gap_agent
from src.agents.interview_prep import interview_prep_agent
from src.agents.application_writer import application_writer_agent


# ==========================================
# 1. Create Graph Builder
# ==========================================

workflow = StateGraph(CareerForgeState)


# ==========================================
# 2. Register Agents as Nodes
# ==========================================

workflow.add_node("job_analyst", job_analyst_agent)

workflow.add_node("resume_analyzer", resume_analyzer_agent)

workflow.add_node("skill_gap", skill_gap_agent)

workflow.add_node("interview_prep", interview_prep_agent)

workflow.add_node("application_writer", application_writer_agent)


# ==========================================
# 3. Define Workflow Connections
# ==========================================

# Start both independent agents in parallel
workflow.add_edge(START, "job_analyst")
workflow.add_edge(START, "resume_analyzer")


# Wait for both analyses before skill gap analysis
workflow.add_edge("job_analyst", "skill_gap")
workflow.add_edge("resume_analyzer", "skill_gap")


# Generate interview questions and application materials
workflow.add_edge("skill_gap", "interview_prep")
workflow.add_edge("skill_gap", "application_writer")


# Finish workflow after both generation agents complete
workflow.add_edge("interview_prep", END)
workflow.add_edge("application_writer", END)


# ==========================================
# 4. Compile Graph
# ==========================================

careerforge_graph = workflow.compile()


print("CareerForge AI LangGraph workflow compiled successfully!")
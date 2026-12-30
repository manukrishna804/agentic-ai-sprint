from langgraph.graph import StateGraph, START, END

from graph.state import ReviewState

from graph.nodes import (
    run_bug_agent,
    run_security_agent,
    run_quality_agent,
    merge_findings,
    generate_final_report
)


def build_review_graph():
    """Build the CodeSentinel AI multi-agent workflow."""

    builder = StateGraph(ReviewState)

    # Register nodes
    builder.add_node("bug_agent", run_bug_agent)
    builder.add_node("security_agent", run_security_agent)
    builder.add_node("quality_agent", run_quality_agent)

    builder.add_node("merge_findings", merge_findings)
    builder.add_node("generate_report", generate_final_report)

    # Start all three agents in parallel
    builder.add_edge(START, "bug_agent")
    builder.add_edge(START, "security_agent")
    builder.add_edge(START, "quality_agent")

    # Wait for all agents before merging findings
    builder.add_edge(
        ["bug_agent", "security_agent", "quality_agent"],
        "merge_findings"
    )

    # Generate final report after merging
    builder.add_edge(
        "merge_findings",
        "generate_report"
    )

    # Finish workflow
    builder.add_edge(
        "generate_report",
        END
    )

    return builder.compile()


# Compile the workflow
review_graph = build_review_graph()
from typing import TypedDict, List, Dict, Any


class WorkflowState(TypedDict):

    # Execution information
    execution_id: str
    user_request: str

    # Workflow planning
    workflow_steps: List[Dict[str, Any]]
    current_step: int
    completed_steps: List[str]

    # Execution results
    step_results: Dict[str, Any]
    execution_status: str
    error_message: str

    # Website information
    website_path: str
    website_url: str
    generated_files: List[str]
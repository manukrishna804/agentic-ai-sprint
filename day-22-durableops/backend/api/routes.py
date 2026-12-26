import sys
import uuid
import subprocess

from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from backend.agent.durable_graph import build_durable_graph
from backend.execution.control_store import request_stop


app = FastAPI(
    title="DurableOps API",
    description="Durable Workflow Execution and Recovery Platform",
    version="1.0.0"
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

LOG_DIR = PROJECT_ROOT / "workspace" / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)


class WorkflowRequest(BaseModel):
    user_request: str

@app.post("/workflow/start")
def start_workflow(request: WorkflowRequest):

    execution_id = str(uuid.uuid4())

    graph = build_durable_graph()

    initial_state = {
        "execution_id": execution_id,
        "user_request": request.user_request,
        "workflow_steps": [],
        "current_step": 0,
        "completed_steps": [],
        "step_results": {},
        "execution_status": "starting",
        "error_message": ""
    }

    config = {
        "configurable": {
            "thread_id": execution_id
        }
    }

    # Create initial checkpoint
    graph.update_state(config, initial_state)

    # Launch background worker
    launch_worker(
        "start",
        execution_id,
        request.user_request
    )

    return {
        "execution_id": execution_id,
        "status": "started",
        "message": "Workflow initialized and worker launched."
    }
def launch_worker(mode, execution_id, user_request=None):

    command = [
        sys.executable,
        "-m",
        "backend.execution.worker",
        mode,
        execution_id
    ]

    if user_request:
        command.append(user_request)

    log_path = LOG_DIR / f"{execution_id}.log"

    with open(log_path, "a", encoding="utf-8") as log_file:

        subprocess.Popen(
            command,
            cwd=PROJECT_ROOT,
            stdout=log_file,
            stderr=subprocess.STDOUT,
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
            if sys.platform == "win32" else 0
        )




@app.get("/workflow/{execution_id}")
def get_workflow_status(execution_id: str):

    graph = build_durable_graph()

    config = {
        "configurable": {
            "thread_id": execution_id
        }
    }

    checkpoint = graph.get_state(config)

    if not checkpoint.values:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found."
        )

    state = checkpoint.values

    return {
        "execution_id": execution_id,

        "status": state.get(
            "execution_status",
            "starting"
        ),

        "current_step": state.get(
            "current_step",
            0
        ),

        "completed_steps": state.get(
            "completed_steps",
            []
        ),

        "total_steps": len(
            state.get("workflow_steps", [])
        ),

        "website_path": state.get(
            "website_path",
            ""
        ),

        "website_url": state.get(
            "website_url",
            ""
        ),

        "generated_files": state.get(
            "generated_files",
            []
        ),

        "error": state.get(
            "error_message",
            ""
        )
    }
@app.post("/workflow/{execution_id}/stop")
def stop_workflow(execution_id: str):

    graph = build_durable_graph()

    config = {
        "configurable": {
            "thread_id": execution_id
        }
    }

    checkpoint = graph.get_state(config)

    if not checkpoint.values:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found."
        )

    if checkpoint.values["execution_status"] != "running":
        raise HTTPException(
            status_code=400,
            detail="Workflow is not running."
        )

    request_stop(execution_id)

    return {
        "execution_id": execution_id,
        "message": "Stop request submitted."
    }


@app.post("/workflow/{execution_id}/resume")
def resume_workflow(execution_id: str):

    graph = build_durable_graph()

    config = {
        "configurable": {
            "thread_id": execution_id
        }
    }

    checkpoint = graph.get_state(config)

    if not checkpoint.values:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found."
        )

    if checkpoint.values["execution_status"] != "paused":
        raise HTTPException(
            status_code=400,
            detail="Only paused workflows can be resumed."
        )

    launch_worker(
        "resume",
        execution_id
    )

    return {
        "execution_id": execution_id,
        "status": "resuming",
        "message": "Workflow resume worker launched."
    }
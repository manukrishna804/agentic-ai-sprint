# DurableOps Architecture

## Project Objective

Build a fault-tolerant AI workflow execution
platform that can recover interrupted workflows
without repeating completed operations.

## Core Components

1. Streamlit Dashboard
2. FastAPI Backend
3. LangGraph Agent
4. Background Worker
5. SQLite Database
6. LangGraph Checkpointer
7. Retry and Recovery Manager

## Execution Lifecycle

1. User creates a workflow.
2. AI planner generates execution steps.
3. Background worker starts execution.
4. Each operation executes independently.
5. Execution state is checkpointed.
6. Failures trigger retry mechanisms.
7. Worker crashes can be recovered.
8. User resumes interrupted workflows.
9. Completed operations are not duplicated.

## Reliability Goals

- Persistent workflow state.
- Crash recovery.
- Idempotent operations.
- Exponential backoff.
- Zero duplicate operations after recovery.
- Measurable recovery time.
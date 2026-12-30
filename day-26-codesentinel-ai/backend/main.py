import time

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from graph.supervisor import review_graph


# =====================================================
# FASTAPI APPLICATION
# =====================================================

app = FastAPI(
    title="CodeSentinel AI API",
    description="Multi-Agent AI Code Review System",
    version="1.0.0"
)


# =====================================================
# CORS CONFIGURATION
# =====================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:8501",
    "http://127.0.0.1:8501"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =====================================================
# REQUEST SCHEMA
# =====================================================

class ReviewRequest(BaseModel):

    code: str = Field(
        ...,
        min_length=1,
        description="Source code to analyze"
    )

    language: str = Field(
        default="Python",
        description="Programming language"
    )


# =====================================================
# HEALTH CHECK
# =====================================================

@app.get("/")
def home():

    return {
        "application": "CodeSentinel AI",
        "status": "running",
        "message": "Multi-Agent Code Review API is ready"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "CodeSentinel AI"
    }


# =====================================================
# CODE REVIEW ENDPOINT
# =====================================================

@app.post("/api/review")
def analyze_code(request: ReviewRequest):

    if not request.code.strip():

        raise HTTPException(
            status_code=400,
            detail="Source code cannot be empty."
        )

    try:

        print("\n🚀 Starting CodeSentinel AI Review...")

        # Initialize LangGraph state
        initial_state = {

            "code": request.code,

            "bug_findings": [],
            "security_findings": [],
            "quality_findings": [],

            "bug_agent_status": "PENDING",
            "security_agent_status": "PENDING",
            "quality_agent_status": "PENDING",

            "bug_agent_time": 0.0,
            "security_agent_time": 0.0,
            "quality_agent_time": 0.0,

            "bug_agent_retries": 0,
            "security_agent_retries": 0,
            "quality_agent_retries": 0,

            "total_execution_time": 0.0,

            "all_findings": [],

            "final_report": "",

            "errors": [],

            "agent_status": {
                "bug_agent": "PENDING",
                "security_agent": "PENDING",
                "quality_agent": "PENDING",
                "merge": "PENDING",
                "report": "PENDING"
            },

            "processing_status": "STARTED"
        }

        # Execute multi-agent workflow
        start_time = time.perf_counter()

        result = review_graph.invoke(initial_state)

        execution_time = round(
            time.perf_counter() - start_time,
            3
        )

        print("\n✅ Code review completed!")

        # Calculate severity statistics
        findings = result.get("all_findings", [])

        severity_counts = {
            "CRITICAL": 0,
            "HIGH": 0,
            "MEDIUM": 0,
            "LOW": 0
        }

        for finding in findings:

            severity = finding.get(
                "severity",
                "LOW"
            ).upper()

            if severity in severity_counts:
                severity_counts[severity] += 1

        # Prepare API response
        response = {

            "status": result.get(
                "processing_status",
                "COMPLETED"
            ),

            "language": request.language,

            "total_execution_time": execution_time,

            "total_findings": len(findings),

            "severity_counts": severity_counts,

            "findings": findings,

            "agent_status": result.get(
                "agent_status",
                {}
            ),

            "agent_metrics": {

                "bug_agent": {
                    "execution_time": result.get(
                        "bug_agent_time", 0
                    ),
                    "retries": result.get(
                        "bug_agent_retries", 0
                    )
                },

                "security_agent": {
                    "execution_time": result.get(
                        "security_agent_time", 0
                    ),
                    "retries": result.get(
                        "security_agent_retries", 0
                    )
                },

                "quality_agent": {
                    "execution_time": result.get(
                        "quality_agent_time", 0
                    ),
                    "retries": result.get(
                        "quality_agent_retries", 0
                    )
                }
            },

            "errors": result.get("errors", []),

            "final_report": result.get(
                "final_report",
                ""
            )
        }

        return response

    except Exception as e:

        print(f"\n❌ Review failed: {str(e)}")

        raise HTTPException(
            status_code=500,
            detail=f"Code review failed: {str(e)}"
        )
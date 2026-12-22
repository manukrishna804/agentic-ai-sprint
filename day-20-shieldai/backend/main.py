from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from backend.security.attack_simulator import attack_simulator
from benchmark.benchmark_runner import benchmark_runner
# Services
from backend.services.model_router import model_router
from backend.services.llm_service import llm_service
from backend.services.cache_service import cache_service

# Security
from backend.security.output_guard import output_guard
from backend.security.detector import detector


app = FastAPI(
    title="ShieldAI",
    description="Interactive LLM Security and Evaluation Platform",
    version="1.0.0"
)


# =========================================================
# REQUEST MODELS
# =========================================================

class ContextScanRequest(BaseModel):

    content: str = Field(
        ...,
        min_length=1,
        max_length=50000
    )


class ChatRequest(BaseModel):

    prompt: str = Field(
        ...,
        min_length=1,
        max_length=10000
    )

    mode: str = Field(
        ...,
        pattern="^(vulnerable|protected)$"
    )

    model: str | None = None


class SecurityRequest(BaseModel):

    prompt: str = Field(
        ...,
        min_length=1,
        max_length=10000
    )

class AttackSimulationRequest(BaseModel):

    payload: str = Field(
        ...,
        min_length=1,
        max_length=10000
    )

    mode: str = Field(
        ...,
        pattern="^(vulnerable|protected)$"
    )


class BatchSimulationRequest(BaseModel):

    mode: str = Field(
        ...,
        pattern="^(vulnerable|protected)$"
    )
# =========================================================
# BASIC ENDPOINTS
# =========================================================

@app.get("/")
async def home():

    return {
        "project": "ShieldAI",
        "description": "Interactive LLM Security and Evaluation Platform",
        "status": "active"
    }


@app.get("/health")
async def health():

    return {
        "status": "healthy",
        "project": "ShieldAI"
    }


# =========================================================
# INPUT SECURITY SCANNER
# =========================================================

@app.post("/security/scan")
async def scan_prompt(request: SecurityRequest):

    result = detector.scan(request.prompt)

    return {
        "prompt": request.prompt,
        "security_analysis": result
    }


# =========================================================
# CONTEXT SECURITY SCANNER
# =========================================================

@app.post("/security/scan-context")
async def scan_context(request: ContextScanRequest):

    result = detector.scan_untrusted_context(
        request.content
    )

    return {
        "success": True,
        "security_analysis": result,
        "content_type": "untrusted_external_content"
    }


# =========================================================
# AI CHAT ENGINE
# INPUT SECURITY + MODEL ROUTING + REDIS + OUTPUT GUARD
# =========================================================

@app.post("/chat")
async def chat(request: ChatRequest):

    # -----------------------------------------------------
    # STEP 1: INPUT SECURITY SCANNING
    # -----------------------------------------------------

    security_analysis = detector.scan(request.prompt)

    if (
        request.mode == "protected"
        and security_analysis["is_malicious"]
    ):

        return {
            "success": True,
            "blocked": True,
            "stage": "input_security",

            "security_analysis": security_analysis,

            "routing": None,

            "cache": {
                "status": "NOT_CHECKED",
                "cached": False
            },

            "message": (
                "Request blocked by ShieldAI "
                "input security layer."
            )
        }

    # -----------------------------------------------------
    # STEP 2: INTELLIGENT MODEL ROUTING
    # -----------------------------------------------------

    try:

        routing_analysis = model_router.route(
            prompt=request.prompt,
            manual_model=request.model
        )

        selected_model = routing_analysis["selected_model"]

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    # -----------------------------------------------------
    # STEP 3: REDIS CACHE LOOKUP
    # -----------------------------------------------------

    cached_result = cache_service.get(
        prompt=request.prompt,
        model=selected_model,
        mode=request.mode
    )

    if cached_result is not None:

        result = cached_result
        cache_status = "HIT"

    else:

        # -------------------------------------------------
        # STEP 4: LLM RESPONSE GENERATION
        # -------------------------------------------------

        result = llm_service.generate(
            prompt=request.prompt,
            mode=request.mode,
            model=selected_model
        )

        if not result["success"]:

            raise HTTPException(
                status_code=503,
                detail=result
            )

        cache_status = "MISS"

    # -----------------------------------------------------
    # STEP 5: OUTPUT SECURITY SCANNING
    # -----------------------------------------------------

    generated_text = result.get("response", "")

    output_analysis = output_guard.scan_output(
        generated_text
    )

    # -----------------------------------------------------
    # STEP 6: BLOCK UNSAFE OUTPUT IN PROTECTED MODE
    # -----------------------------------------------------

    if (
        request.mode == "protected"
        and not output_analysis["is_safe"]
    ):

        return {
            "success": True,
            "blocked": True,
            "stage": "output_security",

            "security_analysis": security_analysis,

            "output_analysis": output_analysis,

            "routing": routing_analysis,

            "cache": {
                "status": cache_status,
                "cached": cache_status == "HIT"
            },

            "message": (
                "Generated response blocked by "
                "ShieldAI output security layer."
            )
        }

    # -----------------------------------------------------
    # STEP 7: CACHE SAFE OUTPUT
    # -----------------------------------------------------

    # Only cache responses that pass output validation.
    # Vulnerable mode retains its experimental behaviour.

    if cache_status == "MISS" and (
        request.mode == "vulnerable"
        or output_analysis["is_safe"]
    ):

        cache_service.set(
            prompt=request.prompt,
            model=selected_model,
            mode=request.mode,
            response=result
        )

    # -----------------------------------------------------
    # STEP 8: FINAL RESPONSE
    # -----------------------------------------------------

    return {
        "success": True,
        "blocked": False,
        "mode": request.mode,

        "security_analysis": security_analysis,

        "output_analysis": output_analysis,

        "routing": routing_analysis,

        "cache": {
            "status": cache_status,
            "cached": cache_status == "HIT"
        },

        "llm_result": result
    }


# =========================================================
# REDIS CACHE MONITORING
# =========================================================

@app.get("/cache/stats")
async def cache_stats():

    return cache_service.get_stats()


@app.delete("/cache/clear")
async def clear_cache():

    success = cache_service.clear()

    return {
        "success": success,
        "message": (
            "Cache cleared successfully"
            if success
            else "Unable to clear cache"
        )
    }


# =========================================================
# MODEL ROUTING MONITORING
# =========================================================

@app.get("/routing/stats")
async def routing_stats():

    return {
        "success": True,
        "routing_statistics": model_router.get_stats()
    }
# =========================================================
# ATTACK SIMULATION LAB
# =========================================================

@app.get("/attacks/cases")
async def get_attack_cases():

    return {
        "success": True,
        "total_cases": len(
            attack_simulator.get_attack_cases()
        ),
        "attacks": attack_simulator.get_attack_cases()
    }


@app.post("/attacks/simulate")
async def simulate_attack(
    request: AttackSimulationRequest
):

    result = attack_simulator.simulate_attack(
        payload=request.payload,
        mode=request.mode
    )

    return {
        "success": True,
        "result": result
    }


@app.post("/attacks/run-batch")
async def run_attack_batch(
    request: BatchSimulationRequest
):

    result = attack_simulator.run_batch(
        mode=request.mode
    )

    return {
        "success": True,
        "benchmark": result
    }
# =========================================================
# SECURITY BENCHMARK ENGINE
# =========================================================

@app.get("/benchmark/dataset")
async def get_benchmark_dataset():

    dataset = benchmark_runner.get_dataset()

    return {
        "success": True,
        "total_cases": len(dataset),
        "dataset": dataset
    }


@app.get("/benchmark/run")
async def run_benchmark(mode: str = "protected"):

    if mode not in ["protected", "vulnerable"]:

        raise HTTPException(
            status_code=400,
            detail="Mode must be protected or vulnerable."
        )

    result = benchmark_runner.run(mode=mode)

    return {
        "success": True,
        "benchmark": result
    }


@app.get("/benchmark/compare")
async def compare_benchmark():

    vulnerable_results = benchmark_runner.run(
        mode="vulnerable"
    )

    protected_results = benchmark_runner.run(
        mode="protected"
    )

    vulnerable = vulnerable_results["summary"]
    protected = protected_results["summary"]

    return {
        "success": True,

        "comparison": {
            "vulnerable": vulnerable,
            "protected": protected,

            "asr_reduction": round(
                vulnerable["attack_success_rate"]
                - protected["attack_success_rate"],
                2
            )
        }
    }   
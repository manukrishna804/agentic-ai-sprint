
import asyncio
import json

from browser_agent.planner import create_task_plan
from browser_agent.browser import execute_browser_task
from browser_agent.reflector import reflect_on_task
from browser_agent.extractor import extract_structured_data
from browser_agent.security import validate_url


MAX_ITERATIONS = 3


def run_agent(url: str, instruction: str):

    print("\n========== WEBPILOT AGENT STARTED ==========")

    # Step 1: Validate URL
    print("\n[Agent] Validating website URL...")

    if not validate_url(url):
        raise ValueError("Invalid or unsafe website URL")

    print("[Agent] URL validation successful.")

    previous_feedback = ""

    # Step 2: Agent execution loop
    for iteration in range(1, MAX_ITERATIONS + 1):

        print(f"\n========== ITERATION {iteration} ==========")

        # Step 3: Planning
        print("\n[Agent] AI is selecting browser tools...")

        plan = create_task_plan(
            instruction,
            previous_feedback
        )

        print("[Agent] Selected tools:", plan["actions"])
        print("[Agent] Output fields:", plan["output_fields"])

        # Step 4: Browser execution
        print("\n[Agent] Executing browser tools...")

        browser_result = asyncio.run(
            execute_browser_task(url, plan)
        )

        # Step 5: Observation
        print("\n[Agent] Observing website results...")

        content = browser_result.get("content", "")

        if not content:
            print("[Agent] No website content collected.")
            previous_feedback = "Browser returned empty website content."
            continue

        # Step 6: Structured extraction
        print("\n[Agent] Extracting structured information...")

        extracted_data = extract_structured_data(
            content,
            plan["output_fields"]
        )

        extracted_items = extracted_data.model_dump()

        print(
            "[Agent] Extracted records:",
            len(extracted_items.get("items", []))
        )

        # Step 7: Reflection on actual extracted results
        print("\n[Agent] Evaluating extracted results...")

        reflection_content = json.dumps(
            extracted_items,
            ensure_ascii=False
        )

        reflection = reflect_on_task(
            instruction,
            reflection_content
        )

        print("\n[Reflection]", reflection)

        # Step 8: Decision
        if reflection.get("completed", False):

            print("\n[Agent] Task successfully completed!")

            return {
                "status": "completed",
                "iterations": iteration,
                "plan": plan,
                "reflection": reflection,
                "browser_result": browser_result,
                "extracted_data": extracted_items
            }

        # Step 9: Replanning
        print("\n[Agent] Task incomplete. Replanning...")

        previous_feedback = (
            f"Previous plan: {plan}\n"
            f"Reflection reason: {reflection.get('reason', '')}\n"
            f"Suggested next action: "
            f"{reflection.get('next_action', '')}"
        )

    # Step 10: Maximum iterations
    print("\n[Agent] Maximum iterations reached.")

    return {
        "status": "failed",
        "iterations": MAX_ITERATIONS,
        "message": "Maximum iterations reached."
    }

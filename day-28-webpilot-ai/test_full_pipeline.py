import asyncio
import json

from browser_agent.planner import create_task_plan
from browser_agent.browser import execute_browser_task
from browser_agent.extractor import extract_structured_data


async def main():

    url = "https://www.python.org"

    instruction = """
    Open Python.org and search for Python.
    Extract important page titles and descriptions.
    """

    # STEP 1: Generate AI plan
    print("\n[1] Generating AI task plan...")

    plan = create_task_plan(instruction)

    print("Task plan generated:", plan)

    # STEP 2: Execute browser task
    print("\n[2] Executing browser task...")

    browser_result = await execute_browser_task(
        url,
        plan
    )

    print("Browser execution completed!")

    # STEP 3: Extract structured information
    print("\n[3] Extracting structured information...")

    extracted_data = extract_structured_data(
        browser_result["content"],
        plan["output_fields"]
    )

    print("\n[4] Final structured results:")

    print(
        extracted_data.model_dump_json(indent=4)
    )

    # STEP 4: Save results
    with open(
        "outputs/results/extracted_data.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            extracted_data.model_dump(),
            file,
            indent=4
        )

    print("\n[Success] Results saved!")


if __name__ == "__main__":

    asyncio.run(main())
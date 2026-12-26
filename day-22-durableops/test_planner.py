from backend.agent.planner import generate_workflow


request = """
Prepare a Python application for deployment.
Validate the configuration, install dependencies,
run tests, build the application and generate
a deployment report.
"""


result = generate_workflow(request)


print("\nWORKFLOW NAME:")
print(result["workflow_name"])


print("\nGENERATED EXECUTION PLAN:")

for step in result["steps"]:

    print(
        f'{step["step_id"]}: {step["name"]}'
    )

    print(
        f'Description: {step["description"]}'
    )

    print("-" * 50)
from browser_agent.planner import create_task_plan


instruction = """
Open a website and search for Python programming courses.
Extract the course name, price and URL.
"""

plan = create_task_plan(instruction)

print("\n========== AI TASK PLAN ==========\n")

print(plan)
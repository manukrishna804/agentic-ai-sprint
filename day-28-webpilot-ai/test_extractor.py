from browser_agent.extractor import extract_structured_data

sample_content = """
Python Programming Courses

1. Python for Beginners
Description: Learn Python fundamentals.

2. Advanced Python
Description: Learn advanced Python programming.
"""

result = extract_structured_data(
    sample_content,
    ["title", "description", "url"]
)

print("\n========== EXTRACTED DATA ==========\n")

print(result.model_dump_json(indent=4))
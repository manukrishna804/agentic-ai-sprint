from src.tool_schemas import TOOL_SCHEMAS

print("Available Tools:\n")

for tool in TOOL_SCHEMAS:
    print("Tool:", tool["name"])
    print("Description:", tool["description"])
    print("Required:", tool["required"])
    print("-" * 40)
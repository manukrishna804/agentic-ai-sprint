from src.planner import get_next_action

query = "Calculate 25% of 80."

action, usage = get_next_action(query, [])

print("\nPlanner Response:")
print(action)

print("\nToken Usage:")
print("Input:", usage.prompt_tokens)
print("Output:", usage.completion_tokens)
print("Total:", usage.total_tokens)
from src.planner import get_next_action


query = "Calculate 15% of the average of 100, 200 and 300."

action, usage = get_next_action(
    user_query=query,
    observations=[]
)

print("\nSelected Action:")
print(action)

print("\nToken Usage:")
print("Input tokens:", usage.prompt_tokens)
print("Output tokens:", usage.completion_tokens)
print("Total tokens:", usage.total_tokens)
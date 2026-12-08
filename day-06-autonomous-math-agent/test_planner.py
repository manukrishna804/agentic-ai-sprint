from src.planner import get_next_action

if __name__ == "__main__":

    query = "Calculate 25% of 80."

    action, usage = get_next_action(
        user_query=query,
        observations=[]
    )

    print("\nPlanner Response:")
    print(action)

    print("\nToken Usage:")
    print(f"Input Tokens: {usage.prompt_tokens}")
    print(f"Output Tokens: {usage.completion_tokens}")
    print(f"Total Tokens: {usage.total_tokens}")
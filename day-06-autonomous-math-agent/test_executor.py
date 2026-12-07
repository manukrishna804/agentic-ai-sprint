from src.executor import execute_action


action = {
    "action": "statistics",
    "parameters": {
        "numbers": [100, 200, 300],
        "operation": "mean"
    }
}

result = execute_action(action)

print("Execution Result:")
print(result)
from src.validator import validate_action


# Valid action
valid_action = {
    "action": "percentage",
    "parameters": {
        "number": 200,
        "percent": 15
    }
}

print("Valid action:", validate_action(valid_action))


# Invalid action
invalid_action = {
    "action": "percentage",
    "parameters": {
        "number": 200
    }
}

try:
    validate_action(invalid_action)

except ValueError as error:
    print("Invalid action detected:", error)


# Unknown tool
unknown_action = {
    "action": "unknown_tool",
    "parameters": {}
}

try:
    validate_action(unknown_action)

except ValueError as error:
    print("Unknown action detected:", error)
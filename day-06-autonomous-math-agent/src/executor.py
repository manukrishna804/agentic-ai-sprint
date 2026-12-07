from src.validator import validate_action
from src.tools import (
    calculator,
    power,
    square_root,
    percentage,
    statistics_tool
)


def execute_action(action_data):
    validate_action(action_data)
    action = action_data.get("action")
    parameters = action_data.get("parameters", {})

    if action == "calculator":

        result = calculator(
            parameters["a"],
            parameters["b"],
            parameters["operation"]
        )

    elif action == "power":

        result = power(
            parameters["base"],
            parameters["exponent"]
        )

    elif action == "square_root":

        result = square_root(
            parameters["number"]
        )

    elif action == "percentage":

        result = percentage(
            parameters["number"],
            parameters["percent"]
        )

    elif action == "statistics":

        result = statistics_tool(
            parameters["numbers"],
            parameters["operation"]
        )

    elif action == "finish":

        return {
            "status": "finished",
            "result": parameters.get("answer")
        }

    else:

        raise ValueError(f"Unknown action: {action}")

    return {
        "status": "success",
        "action": action,
        "result": result
    }
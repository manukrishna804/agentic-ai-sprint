from src.tool_schemas import TOOL_SCHEMAS


def validate_action(action_data):

    if not isinstance(action_data, dict):
        raise ValueError("Action must be a dictionary")

    action_name = action_data.get("action")
    parameters = action_data.get("parameters")

    if not isinstance(action_name, str):
        raise ValueError("Action name must be a string")

    if not isinstance(parameters, dict):
        raise ValueError("Parameters must be a dictionary")

    # Find the selected tool
    tool = next(
        (t for t in TOOL_SCHEMAS if t["name"] == action_name),
        None
    )

    if tool is None:
        raise ValueError(f"Unknown action: {action_name}")

    # Check required parameters
    for parameter in tool["required"]:

        if parameter not in parameters:
            raise ValueError(
                f"Missing required parameter: {parameter}"
            )

    # Check unexpected parameters
    allowed_parameters = set(tool["parameters"].keys())

    unexpected = set(parameters.keys()) - allowed_parameters

    if unexpected:
        raise ValueError(
            f"Unexpected parameters: {unexpected}"
        )

    # Validate numeric values
    for key, value in parameters.items():

        if key in ["a", "b", "base", "exponent",
                   "number", "percent", "answer"]:

            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"{key} must be numeric")

        if key == "numbers":

            if not isinstance(value, list) or not value:
                raise ValueError("numbers must be a non-empty list")

            if any(
                isinstance(n, bool) or not isinstance(n, (int, float))
                for n in value
            ):
                raise ValueError("All list values must be numeric")

    return True
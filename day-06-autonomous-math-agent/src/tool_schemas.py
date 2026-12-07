TOOL_SCHEMAS = [
    {
        "name": "calculator",
        "description": "Perform basic arithmetic calculations.",
        "parameters": {
            "a": "number",
            "b": "number",
            "operation": {
                "type": "string",
                "allowed_values": [
                    "add",
                    "subtract",
                    "multiply",
                    "divide"
                ]
            }
        },
        "required": ["a", "b", "operation"]
    },

    {
        "name": "power",
        "description": "Calculate a number raised to a power.",
        "parameters": {
            "base": "number",
            "exponent": "number"
        },
        "required": ["base", "exponent"]
    },

    {
        "name": "square_root",
        "description": "Calculate the square root of a number.",
        "parameters": {
            "number": "number"
        },
        "required": ["number"]
    },

    {
        "name": "percentage",
        "description": "Calculate a percentage of a given number.",
        "parameters": {
            "number": "number",
            "percent": "number"
        },
        "required": ["number", "percent"]
    },

    {
        "name": "statistics",
        "description": "Calculate statistical values from a list.",
        "parameters": {
            "numbers": "list[number]",
            "operation": {
                "type": "string",
                "allowed_values": ["mean", "median"]
            }
        },
        "required": ["numbers", "operation"]
    },

    {
        "name": "finish",
        "description": "Finish the task and return the final answer.",
        "parameters": {
            "answer": "number"
        },
        "required": ["answer"]
    }
]
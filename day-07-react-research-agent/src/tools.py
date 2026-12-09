import ast
import operator
import math
from html import unescape
from bs4 import BeautifulSoup

def calculator(expression: str):
    """
    Safely evaluates basic mathematical expressions.
    """

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    functions = {
        "sqrt": math.sqrt,
        "abs": abs,
        "round": round,
    }

    def evaluate(node):

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value

        elif isinstance(node, ast.BinOp):
            op_type = type(node.op)

            if op_type not in operators:
                raise ValueError("Unsupported operator")

            left = evaluate(node.left)
            right = evaluate(node.right)

            return operators[op_type](left, right)

        elif isinstance(node, ast.UnaryOp):
            op_type = type(node.op)

            if op_type not in operators:
                raise ValueError("Unsupported unary operator")

            return operators[op_type](evaluate(node.operand))

        elif isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise ValueError("Invalid function")

            function_name = node.func.id

            if function_name not in functions:
                raise ValueError("Unsupported function")

            args = [evaluate(arg) for arg in node.args]

            return functions[function_name](*args)

        raise ValueError("Invalid mathematical expression")

    try:
        tree = ast.parse(expression, mode="eval")

        result = evaluate(tree.body)

        return str(result)

    except Exception as e:
        return f"Calculator Error: {str(e)}"
import requests


def web_search(query: str):
    """
    Search Wikipedia for relevant information.
    """

    url = "https://en.wikipedia.org/w/api.php"

    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "format": "json",
        "srlimit": 3
    }

    headers = {
        "User-Agent": "ReactResearchAssistant/1.0"
    }

    try:
        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        results = data.get("query", {}).get("search", [])

        if not results:
            return "No relevant information found."

        output = []

        for index, result in enumerate(results, start=1):

            title = result.get("title", "")
            snippet = BeautifulSoup(
                result.get("snippet", ""),
                "html.parser"
            ).get_text(" ", strip=True)

            snippet = unescape(snippet)
            output.append(
                f"{index}. {title}\n{snippet}"
            )

        return "\n\n".join(output)

    except requests.RequestException as e:
        return f"Search Error: {str(e)}"
from datetime import datetime


def get_datetime():
    """
    Returns current date and time.
    """

    now = datetime.now().astimezone()

    return {
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "year": now.year
    }
# Available tools

TOOLS = {

    "calculator": {
        "function": calculator,
        "description": "Performs mathematical calculations. "
                       "Input: mathematical expression."
    },

    "web_search": {
        "function": web_search,
        "description": "Searches Wikipedia for information. "
                       "Input: search query."
    },

    "get_datetime": {
        "function": get_datetime,
        "description": "Returns current date, time and year. "
                       "Requires no input."
    }

}
def execute_tool(tool_name: str, arguments: dict):

    if tool_name not in TOOLS:
        return f"Error: Unknown tool '{tool_name}'"

    try:

        tool_function = TOOLS[tool_name]["function"]

        result = tool_function(**arguments)

        return result

    except Exception as e:

        return f"Tool Execution Error: {str(e)}"

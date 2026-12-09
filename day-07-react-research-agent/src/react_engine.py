import json
import re
import time

from llm import get_llm_response
from tools import TOOLS, execute_tool

from rich.console import Console
from rich.panel import Panel

console = Console()


SYSTEM_PROMPT = """
You are a ReAct research assistant.

Your job is to solve user queries using the available tools.

AVAILABLE TOOLS:

1. calculator
   Description: Performs mathematical calculations.
   Arguments: {"expression": "mathematical expression"}

2. web_search
   Description: Searches Wikipedia for information.
   Arguments: {"query": "search query"}

3. get_datetime
   Description: Gets the current date and time.
   Arguments: {}

IMPORTANT RULES:

1. Follow the Thought -> Action -> Observation process.
2. Select an appropriate tool whenever external information or calculation is required.
3. Use previous observations when making your next decision.
4. Never invent tool results.
5. Do not repeatedly call the same tool without a reason.
6. If sufficient information is available, provide the final answer.
7. Keep the thought field as a brief action rationale.
8. Return ONLY valid JSON. Do not use Markdown code blocks.
9. Do NOT use native function calling or tool calling.

Return the selected tool name and arguments as JSON text only.

RESPONSE FORMAT:

{
    "thought": "Brief explanation of the next action",
    "action": "calculator OR web_search OR get_datetime OR final_answer",
    "arguments": {},
    "final_answer": ""
}

For a final response, use:

{
    "thought": "I have enough information to answer.",
    "action": "final_answer",
    "arguments": {},
    "final_answer": "Your final response"
}
"""


def parse_llm_response(content):
    """
    Converts the LLM JSON response into a Python dictionary.
    """

    content = content.strip()

    # Remove Markdown code fences if present
    content = re.sub(r"^```(?:json)?\s*", "", content)
    content = re.sub(r"\s*```$", "", content)

    try:
        decision = json.loads(content)

    except json.JSONDecodeError as e:
        raise ValueError(
            f"Invalid JSON response from LLM: {content}"
        ) from e

    if not isinstance(decision, dict):
        raise ValueError("LLM response must be a JSON object.")

    required_fields = {
        "thought",
        "action",
        "arguments",
        "final_answer"
    }

    if not required_fields.issubset(decision.keys()):
        raise ValueError("LLM response is missing required fields.")

    if not isinstance(decision["arguments"], dict):
        raise ValueError("Arguments must be a JSON object.")

    return decision


def run_react_agent(user_query, max_steps=8):
    """
    Runs the ReAct reasoning and tool execution loop.
    """

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_query
        }
    ]

    total_tokens = 0
    total_latency = 0
    steps = []

    # Display user query
    console.print(
        Panel(
            user_query,
            title="[bold cyan]User Query[/bold cyan]",
            border_style="cyan",
            padding=(1, 2)
        )
    )

    for step_number in range(1, max_steps + 1):

        response = get_llm_response(messages)

        total_tokens += response["usage"]["total_tokens"]
        total_latency += response["latency_seconds"]

        decision = parse_llm_response(response["content"])

        thought = decision["thought"]
        action = decision["action"]
        arguments = decision["arguments"]

        # Display ReAct thought and action
        console.print(
            Panel(
                f"[bold yellow]Thought:[/bold yellow]\n"
                f"{thought}\n\n"
                f"[bold cyan]Action:[/bold cyan]\n"
                f"{action}\n\n"
                f"[bold magenta]Arguments:[/bold magenta]\n"
                f"{json.dumps(arguments, indent=4)}",
                title=f"[bold]ReAct Step {step_number}[/bold]",
                border_style="yellow",
                padding=(1, 2)
            )
        )

        steps.append({
            "step": step_number,
            "thought": thought,
            "action": action,
            "arguments": arguments
        })

        # Check whether the agent has finished
        if action == "final_answer":

            final_answer = decision["final_answer"]

            if not final_answer:
                raise ValueError(
                    "LLM selected final_answer but provided no answer."
                )

            # Display final answer
            console.print(
                Panel(
                    final_answer,
                    title="[bold green]Final Answer[/bold green]",
                    border_style="green",
                    padding=(1, 2)
                )
            )

            return {
                "query": user_query,
                "final_answer": final_answer,
                "steps": steps,
                "total_steps": step_number,
                "total_tokens": total_tokens,
                "total_latency": round(total_latency, 3),
                "success": True
            }

        # Validate selected tool
        if action not in TOOLS:

            observation = {
                "error": f"Unknown tool: {action}",
                "available_tools": list(TOOLS.keys())
            }

            console.print(
                Panel(
                    str(observation),
                    title="[bold red]Tool Error[/bold red]",
                    border_style="red",
                    padding=(1, 2)
                )
            )

        else:

            # Execute selected tool
            observation = execute_tool(action, arguments)

            # Display tool observation
            console.print(
                Panel(
                    json.dumps(observation, indent=4, default=str),
                    title=f"[bold green]Observation: {action}[/bold green]",
                    border_style="green",
                    padding=(1, 2)
                )
            )

        # Add LLM decision and tool observation to conversation
        messages.append({
            "role": "assistant",
            "content": response["content"]
        })

        messages.append({
            "role": "user",
            "content": (
                "TOOL OBSERVATION:\n"
                + json.dumps(observation, default=str)
                + "\n\nUse this observation to decide your next action."
            )
        })

    # Maximum steps reached
    final_message = "Maximum reasoning steps reached."

    console.print(
        Panel(
            final_message,
            title="[bold red]Execution Stopped[/bold red]",
            border_style="red",
            padding=(1, 2)
        )
    )

    return {
        "query": user_query,
        "final_answer": final_message,
        "steps": steps,
        "total_steps": max_steps,
        "total_tokens": total_tokens,
        "total_latency": round(total_latency, 3),
        "success": False
    }
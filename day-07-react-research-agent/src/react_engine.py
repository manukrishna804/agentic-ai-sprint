import json
import re
import time

from llm import get_llm_response
from tools import TOOLS, execute_tool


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

    for step_number in range(1, max_steps + 1):

        print(f"\n========== STEP {step_number} ==========")

        # 1. Ask the LLM to decide the next action
        response = get_llm_response(messages)

        total_tokens += response["usage"]["total_tokens"]
        total_latency += response["latency_seconds"]

        # 2. Parse the LLM decision
        decision = parse_llm_response(response["content"])

        thought = decision["thought"]
        action = decision["action"]
        arguments = decision["arguments"]

        print("\nTHOUGHT:")
        print(thought)

        print("\nACTION:")
        print(action)

        steps.append({
            "step": step_number,
            "thought": thought,
            "action": action,
            "arguments": arguments
        })

        # 3. Check whether the agent has finished
        if action == "final_answer":

            final_answer = decision["final_answer"]

            if not final_answer:
                raise ValueError(
                    "LLM selected final_answer but provided no answer."
                )

            print("\nFINAL ANSWER:")
            print(final_answer)

            return {
                "query": user_query,
                "final_answer": final_answer,
                "steps": steps,
                "total_steps": step_number,
                "total_tokens": total_tokens,
                "total_latency": round(total_latency, 3),
                "success": True
            }

        # 4. Validate selected tool
        if action not in TOOLS:
            observation = {
                "error": f"Unknown tool: {action}",
                "available_tools": list(TOOLS.keys())
            }

        else:

            # 5. Execute the selected tool
            print("\nOBSERVATION:")

            observation = execute_tool(action, arguments)

            print(observation)

        # 6. Add LLM decision and tool observation to conversation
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
    return {
        "query": user_query,
        "final_answer": "Maximum reasoning steps reached.",
        "steps": steps,
        "total_steps": max_steps,
        "total_tokens": total_tokens,
        "total_latency": round(total_latency, 3),
        "success": False
    }
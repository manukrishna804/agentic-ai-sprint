from utils.calculator import calculate
from utils.token_tracker import record_usage
def tools_node(state):

    print("\n[TOOLS NODE EXECUTED]")

    query = state["query"]

    # Extract mathematical expression using Groq
    from classifier import llm

    prompt = f"""
    Extract the mathematical expression from the user's query.

    Return ONLY the mathematical expression.
    Do not provide explanations.

    Examples:
    Calculate 500 * 25 -> 500 * 25
    What is 25 percent of 800? -> 800 * 25 / 100
    Add 100 and 200 -> 100 + 200
    What is the square of 12? -> 12 ** 2

    User Query: {query}
    """

    response = llm.invoke(prompt)
    usage = response.usage_metadata
    record_usage("tools", usage)

    expression = response.content.strip()

    print("\n[EXTRACTED EXPRESSION]")
    print(expression)

    # Execute calculation
    result = calculate(expression)

    print("\n[CALCULATION RESULT]")
    print(result)

    return {
        "response": f"Calculation: {expression}\nResult: {result}"
    }
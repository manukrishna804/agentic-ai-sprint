from tools import (
    calculator,
    web_search,
    get_datetime,
    execute_tool
)


print("\n--- CALCULATOR TEST ---")

print(calculator("25 * 16"))

print(calculator("sqrt(225)"))


print("\n--- WEB SEARCH TEST ---")

print(web_search("Python programming language"))


print("\n--- DATE TIME TEST ---")

print(get_datetime())


print("\n--- TOOL EXECUTION TEST ---")

print(
    execute_tool(
        "calculator",
        {"expression": "15 * 10"}
    )
)
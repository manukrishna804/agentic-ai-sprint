from backend.tools.terminal_tool import TerminalTool


terminal = TerminalTool()


def display_result(title, result):

    print(f"\n{'=' * 50}")
    print(title)
    print("=" * 50)

    print("Success:", result["success"])

    print("\nSTDOUT:")
    print(result["stdout"])

    print("\nSTDERR:")
    print(result["stderr"])


# TEST 1: Execute Python application

result = terminal.execute([
    "python",
    "main.py"
])

display_result(
    "PYTHON APPLICATION EXECUTION",
    result
)


# TEST 2: Run automated tests

result = terminal.execute([
    "pytest",
    "-v"
])

display_result(
    "AUTOMATED TEST EXECUTION",
    result
)


# TEST 3: Install dependencies

result = terminal.execute([
    "pip",
    "install",
    "-r",
    "requirements.txt"
])

display_result(
    "DEPENDENCY INSTALLATION",
    result
)


# TEST 4: Security validation

try:

    terminal.execute([
        "cmd",
        "/c",
        "dir"
    ])

except PermissionError as error:

    print("\nSECURITY VALIDATION PASSED")
    print(error)
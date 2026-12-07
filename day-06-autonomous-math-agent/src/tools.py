import math
from statistics import mean, median


def calculator(a: float, b: float, operation: str):
    """Perform basic arithmetic operations."""

    operations = {
        "add": lambda: a + b,
        "subtract": lambda: a - b,
        "multiply": lambda: a * b,
        "divide": lambda: a / b if b != 0 else None,
    }

    if operation not in operations:
        raise ValueError("Unsupported arithmetic operation")

    if operation == "divide" and b == 0:
        raise ValueError("Division by zero is not allowed")

    return operations[operation]()


def power(base: float, exponent: float):
    """Calculate base raised to an exponent."""

    return base ** exponent


def square_root(number: float):
    """Calculate the square root of a number."""

    if number < 0:
        raise ValueError("Cannot calculate square root of a negative number")

    return math.sqrt(number)


def percentage(number: float, percent: float):
    """Calculate a percentage of a number."""

    return (number * percent) / 100


def statistics_tool(numbers: list, operation: str):
    """Perform statistical calculations."""

    if not numbers:
        raise ValueError("Number list cannot be empty")

    if operation == "mean":
        return mean(numbers)

    elif operation == "median":
        return median(numbers)

    else:
        raise ValueError("Unsupported statistical operation")
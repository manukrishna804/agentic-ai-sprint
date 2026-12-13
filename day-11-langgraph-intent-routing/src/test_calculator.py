from utils.calculator import calculate


test_cases = [
    "500 * 25",
    "100 + 200",
    "500 - 150",
    "100 / 5",
    "2 ** 4",
    "100 % 30",
    "10 / 0"
]


for expression in test_cases:

    result = calculate(expression)

    print(f"Expression: {expression}")
    print(f"Result: {result}")
    print("-" * 40)
from src.agent import run_agent


if __name__ == "__main__":

    print("\n========== AUTONOMOUS MATH AGENT ==========")
    print("Enter your mathematical query.")
    print("Type END on a new line when you finish.\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    query = "\n".join(lines).strip()

    if not query:
        print("Error: Please enter a valid mathematical query.")
    else:
        result = run_agent(query)
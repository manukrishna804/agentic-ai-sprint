from src.agent import run_agent


if __name__ == "__main__":

    query = input(
        "\nEnter your mathematical query: "
    )

    result = run_agent(query)
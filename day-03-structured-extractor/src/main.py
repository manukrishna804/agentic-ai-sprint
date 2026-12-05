from src.extractor import extract_candidate


def main():

    print("====================================")
    print("     CANDIDATE INFORMATION EXTRACTOR")
    print("====================================")

    print("\nEnter candidate information.")
    print("Type END on a separate line when finished.\n")

    lines = []

    # Collect multiline input
    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    # Convert the collected lines into one text string
    text = "\n".join(lines)

    # Check whether the user entered anything
    if not text.strip():
        print("No input provided.")
        return

    # Send input to the extractor
    try:

        candidate, metadata = extract_candidate(
            text,
            return_metadata=True
        )

        print("\n========== EXTRACTED INFORMATION ==========")

        print(candidate.model_dump_json(indent=4))

        print("\n========== EXECUTION METRICS ==========")

        print("Attempts:", metadata["attempts"])
        print("Retries:", metadata["retries"])
        print("Prompt Tokens:", metadata["prompt_tokens"])
        print("Completion Tokens:", metadata["completion_tokens"])
        print("Total Tokens:", metadata["total_tokens"])
        print("Execution Time:", metadata["latency_seconds"], "seconds")

    except Exception as error:

        print("\nExtraction failed:", error)


if __name__ == "__main__":
    main()
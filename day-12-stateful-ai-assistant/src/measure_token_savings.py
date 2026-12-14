
import tiktoken
from langchain_core.messages import HumanMessage, AIMessage
from memory.summarizer import summarize_messages

encoding = tiktoken.get_encoding("cl100k_base")


def run_token_experiment():

    print("\n====================================")
    print("       TOKEN SAVINGS EXPERIMENT")
    print("====================================")

    # Hardcoded conversation
    messages = [
        HumanMessage(content="My name is Manu."),
        AIMessage(content="Nice to meet you, Manu!"),

        HumanMessage(content="I am a fourth-year B.Tech IT student."),
        AIMessage(content="That's great!"),

        HumanMessage(content="I know Python, SQL and basic machine learning."),
        AIMessage(content="Those are useful technical skills."),

        HumanMessage(content="I am learning Agentic AI and LangGraph."),
        AIMessage(content="Great! These are useful technologies."),

        HumanMessage(content="My goal is to become a software engineer."),
        AIMessage(content="Keep building practical projects to strengthen your skills."),
    ]

    # Calculate original conversation tokens
    conversation = "\n".join(
        f"{message.type}: {message.content}"
        for message in messages
    )

    original_tokens = len(encoding.encode(conversation))

    # Generate summarized memory
    summary, usage = summarize_messages(
        messages,
        return_usage=True
    )

    summary_tokens = len(encoding.encode(summary))

    # Calculate token reduction
    tokens_saved = original_tokens - summary_tokens

    savings_percentage = (
        (tokens_saved / original_tokens) * 100
        if original_tokens else 0
    )

    # Display results
    print("\n--- TOKEN METRICS ---")

    print("Original conversation tokens:", original_tokens)
    print("Summarized memory tokens:", summary_tokens)
    print("Tokens saved:", tokens_saved)
    print(f"Token reduction: {savings_percentage:.2f}%")

    print("\n--- SUMMARIZATION API USAGE ---")

    print("Input tokens:", usage["input_tokens"])
    print("Output tokens:", usage["output_tokens"])
    print("Total API tokens:", usage["total_tokens"])

    print("\n--- GENERATED SUMMARY ---")
    print(summary)

    print("\n====================================")
    print("       EXPERIMENT COMPLETED")
    print("====================================")


if __name__ == "__main__":
    run_token_experiment()

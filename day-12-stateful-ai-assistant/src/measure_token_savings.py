import tiktoken

from memory.summarizer import summarize_messages
from langchain_core.messages import HumanMessage, AIMessage


encoding = tiktoken.get_encoding("cl100k_base")


messages = [
    HumanMessage(content="My name is Manu. I am a fourth-year B.Tech IT student."),
    AIMessage(content="Nice to meet you, Manu!"),
    HumanMessage(content="I know Python, SQL, and basic machine learning."),
    AIMessage(content="That's a good foundation for AI development."),
    HumanMessage(content="I am currently learning Agentic AI and LangGraph."),
    AIMessage(content="Great! LangGraph helps build stateful AI workflows."),
    HumanMessage(content="My career goal is to become a software engineer."),
    AIMessage(content="You can build projects to strengthen your portfolio."),
    HumanMessage(content="I am working on a 30-day Agentic AI challenge."),
    AIMessage(content="That's a practical way to develop your skills."),
]


conversation = "\n".join(
    f"{message.type}: {message.content}"
    for message in messages
)


# Original conversation tokens
original_tokens = len(encoding.encode(conversation))


# Generate summary and retrieve actual LLM usage
summary, usage = summarize_messages(
    messages,
    return_usage=True
)


# Summary tokens
summary_tokens = len(encoding.encode(summary))


# Actual summarization API usage
summary_input_tokens = usage["input_tokens"]
summary_output_tokens = usage["output_tokens"]
summary_total_tokens = usage["total_tokens"]


# Token reduction in stored context
tokens_saved = original_tokens - summary_tokens

savings_percentage = (
    tokens_saved / original_tokens
) * 100


print("\n--- TOKEN SAVINGS REPORT ---")

print("Original conversation tokens:", original_tokens)
print("Summarized memory tokens:", summary_tokens)
print("Tokens saved:", tokens_saved)

print(f"Token reduction: {savings_percentage:.2f}%")

print("\n--- SUMMARIZATION API USAGE ---")

print("API input tokens:", summary_input_tokens)
print("API output tokens:", summary_output_tokens)
print("API total tokens:", summary_total_tokens)

print("\n--- GENERATED SUMMARY ---")
print(summary)
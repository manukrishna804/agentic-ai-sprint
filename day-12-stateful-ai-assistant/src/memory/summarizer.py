from llm import llm
from langchain_core.messages import HumanMessage, AIMessage


def summarize_messages(
    messages,
    previous_summary="",
    return_usage=False
):
    conversation = ""

    # Convert messages into readable conversation text
    for message in messages:

        if isinstance(message, HumanMessage):
            role = "User"

        elif isinstance(message, AIMessage):
            role = "Assistant"

        else:
            continue

        conversation += f"{role}: {message.content}\n"

    # Summarization prompt
    prompt = f"""
You are a reliable conversation memory manager.

PREVIOUS SUMMARY:
{previous_summary if previous_summary else "No previous summary."}

NEW CONVERSATION:
{conversation}

Create an updated summary.

IMPORTANT RULES:
1. Never discard important facts from the previous summary.
2. Preserve the user's exact name.
3. Preserve educational background.
4. Preserve technical interests and skills.
5. Preserve career goals.
6. Preserve preferences and ongoing tasks.
7. Do not confuse assistant suggestions with user facts.
8. Do not invent information.

Return a concise, structured summary.
"""

    # Generate summary using Groq
    response = llm.invoke(prompt)

    # Return summary and token usage when requested
    if return_usage:
        return response.content, response.usage_metadata

    # Default: return only summary
    return response.content
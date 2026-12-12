from app.generation.answer_generator import client, MODEL_NAME


QUERY_REWRITE_PROMPT = """
You are a query rewriting assistant for a PDF question-answering system.

Your task is to rewrite the user's latest question into a standalone
search query using the conversation history.

Rules:
1. Resolve references such as "it", "they", "this", and "those"
   using the conversation history.
2. Preserve the original meaning and intent.
3. Do not answer the question.
4. Do not introduce information that is not present in the conversation.
5. If the question is already standalone, keep its meaning unchanged.
6. Return only the rewritten question.
"""


def rewrite_query(
    question: str,
    chat_history: list = None
):
    """
    Rewrite a follow-up question into a standalone retrieval query.
    """

    if not chat_history:
        return question

    # Use the most recent conversation messages.
    recent_history = chat_history[-6:]

    history_text = "\n".join(
        f"{message['role'].upper()}: {message['content']}"
        for message in recent_history
    )

    prompt = f"""
CONVERSATION HISTORY:

{history_text}

LATEST USER QUESTION:

{question}

Rewrite the latest question as a standalone search query.
Return only the rewritten query.
"""

    try:

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": QUERY_REWRITE_PROMPT
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        rewritten_query = (
            response.choices[0].message.content or ""
        ).strip()

        if not rewritten_query:
            return question

        return rewritten_query

    except Exception as error:

        print(f"Query rewriting failed: {error}")

        # Fall back to the original question.
        return question
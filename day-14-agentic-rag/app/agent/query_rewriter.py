from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from app.config import settings


class QueryRewriter:

    def __init__(self):

        self.llm = ChatGroq(
            model=settings.GROQ_MODEL,
            api_key=settings.GROQ_API_KEY,
            temperature=0
        )

        self.prompt = ChatPromptTemplate.from_template("""
You are a search query optimizer for a technical document
research assistant.

The user's question will be used to search uploaded PDF documents.

IMPORTANT:
- Interpret technical terms in the context of the uploaded documents.
- Preserve technical acronyms and their domain-specific meanings.
- Do not replace technical terms with unrelated common meanings.
- Expand acronyms only when their technical meaning is clear.
- Preserve the original intent.
- Return ONLY the improved search query.

Original Question:
{question}

Rewritten Query:
""")

    def rewrite_query(self, question):

        response = self.llm.invoke(
        self.prompt.format(question=question)
        )

        return response.content.strip()
from langchain_groq import ChatGroq
from app.config import settings


class WebAnswerGenerator:

    def __init__(self):
        self.llm = ChatGroq(
            model=settings.GROQ_MODEL,
            api_key=settings.GROQ_API_KEY,
            temperature=0
        )

    def generate_answer(self, question, search_results):

        if not search_results:
            return "No useful web information was found."

        context = ""

        for index, result in enumerate(search_results):

            context += f"""
Source {index + 1}
Title: {result['title']}
URL: {result['url']}
Content: {result['content']}
"""

        prompt = f"""
You are DocuMind AI, an intelligent research assistant.

Answer the user's question using the provided web search results.

Instructions:
1. Provide an accurate and understandable answer.
2. Synthesize information from multiple sources.
3. Do not invent facts.
4. Cite source titles and URLs in your answer.
5. If sources disagree, mention the uncertainty.
6. Do not make claims unsupported by the search results.

WEB SEARCH RESULTS:
{context}

USER QUESTION:
{question}

ANSWER:
"""

        response = self.llm.invoke(prompt)

        return response.content
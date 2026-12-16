from langchain_groq import ChatGroq
from app.config import settings


class AnswerGenerator:

    def __init__(self):
        self.llm = ChatGroq(
            model=settings.GROQ_MODEL,
            api_key=settings.GROQ_API_KEY,
            temperature=0
        )

    def generate_answer(self, query, retrieved_docs):

        if not retrieved_docs:
            return "No relevant information found in the uploaded documents."

        context = ""

        for index, doc in enumerate(retrieved_docs):
            source = doc["metadata"]["source"]
            page = doc["metadata"]["page_number"]

            context += f"""
            Document {index + 1}
            Source: {source}
            Page: {page}
            Content:
            {doc['text']}
            \n
            """

        prompt = f"""
        You are DocuMind AI, an intelligent document research assistant.

        Answer the user's question using ONLY the provided document context.

        Instructions:
        1. Give a clear and accurate answer.
        2. Do not invent information.
        3. If the context does not contain enough information, clearly mention it.
        4. Include source document names and page numbers where relevant.

        DOCUMENT CONTEXT:
        {context}

        USER QUESTION:
        {query}

        ANSWER:
        """

        response = self.llm.invoke(prompt)

        return response.content
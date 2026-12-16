from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

from app.config import settings


class DocumentGrader:

    def __init__(self):

        self.llm = ChatGroq(
            model=settings.GROQ_MODEL,
            api_key=settings.GROQ_API_KEY,
            temperature=0
        )

        self.prompt = ChatPromptTemplate.from_template("""
        You are a document relevance evaluator.

        Determine whether the following document is relevant
        to answering the user's question.

        Question:
        {question}

        Document:
        {document}

        Instructions:
        - Respond with only YES or NO.
        - YES if the document contains information useful
          for answering the question.
        - NO if the document is unrelated or not useful.

        Your decision:
        """)

    def grade_documents(self, question, documents):

        relevant_documents = []

        for doc in documents:

            response = self.llm.invoke(
                self.prompt.format(
                    question=question,
                    document=doc["text"]
                )
            )

            decision = response.content.strip().upper()

            if "YES" in decision:
                relevant_documents.append(doc)

        return relevant_documents
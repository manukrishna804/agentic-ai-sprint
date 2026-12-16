from langchain_groq import ChatGroq
from app.config import settings


class DocumentGrader:

    def __init__(self):

        self.llm = ChatGroq(
            model=settings.GROQ_MODEL,
            api_key=settings.GROQ_API_KEY,
            temperature=0
        )

    def grade_documents(self, question, documents):

        if not documents:
            return []

        # Combine all retrieved documents into one prompt
        context = ""

        for index, doc in enumerate(documents):

            context += f"""
DOCUMENT {index + 1}:
{doc['text']}

"""

        prompt = f"""
You are an intelligent document relevance evaluator.

Evaluate the relevance of each document to the user's question.

USER QUESTION:
{question}

DOCUMENTS:
{context}

INSTRUCTIONS:

1. Evaluate every document independently.
2. Mark YES if the document contains useful information
   for answering the question.
3. Mark NO if the document is unrelated or not useful.
4. Do not mark a document YES merely because it shares
   a few keywords with the question.
5. Return exactly one decision for each document.

OUTPUT FORMAT:

1: YES
2: NO
3: YES

Do not provide explanations.
"""

        # Only ONE LLM request for all documents
        response = self.llm.invoke(prompt)

        decision_text = response.content.upper()

        relevant_documents = []

        # Parse individual decisions
        decisions = {}

        for line in decision_text.splitlines():

            line = line.strip()

            if ":" not in line:
                continue

            parts = line.split(":", 1)

            try:
                document_number = int(parts[0].strip())
            except ValueError:
                continue

            decision = parts[1].strip()

            if decision.startswith("YES"):
                decisions[document_number] = True

            elif decision.startswith("NO"):
                decisions[document_number] = False

        # Keep only explicitly relevant documents
        for index, doc in enumerate(documents, start=1):

            if decisions.get(index) is True:
                relevant_documents.append(doc)

        return relevant_documents
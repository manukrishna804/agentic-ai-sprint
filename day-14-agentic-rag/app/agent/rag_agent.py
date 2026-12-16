
from app.retrieval.retriever import Retriever
from app.agent.document_grader import DocumentGrader
from app.agent.query_rewriter import QueryRewriter
from app.agent.web_search import WebSearch

from app.generation.answer_generator import AnswerGenerator
from app.generation.web_answer_generator import WebAnswerGenerator

from app.config import settings


class RAGAgent:

    def __init__(self, retriever=None):

        # Reuse the session-specific Retriever if provided
        self.retriever = (
            retriever if retriever is not None else Retriever()
        )

        self.grader = DocumentGrader()
        self.rewriter = QueryRewriter()
        self.web_search = WebSearch()

        self.generator = AnswerGenerator()
        self.web_generator = WebAnswerGenerator()

        self.max_retries = settings.MAX_RETRIES

        # Store agent execution history
        self.execution_trace = []

    # --------------------------------------------------
    # 1. Run Agentic RAG
    # --------------------------------------------------

    def run(self, question):

        if not question or not question.strip():
            return "Please enter a valid question."

        # Reset execution history for every new question
        self.execution_trace = []

        current_query = question.strip()

        for attempt in range(self.max_retries + 1):

            print(f"\nAttempt {attempt + 1}")
            print("Query:", current_query)

            # ------------------------------------------
            # Step 1: Retrieve Documents
            # ------------------------------------------

            documents = self.retriever.retrieve(
                current_query,
                top_k=5
            )

            print("Retrieved:", len(documents))

            self.execution_trace.append({
                "step": "Document Retrieval",
                "attempt": attempt + 1,
                "query": current_query,
                "retrieved_chunks": len(documents)
            })

            # ------------------------------------------
            # Step 2: Grade Documents
            # ------------------------------------------

            relevant_docs = self.grader.grade_documents(
                question=question,
                documents=documents
            )

            print("Relevant:", len(relevant_docs))

            self.execution_trace.append({
                "step": "Document Grading",
                "attempt": attempt + 1,
                "retrieved_chunks": len(documents),
                "relevant_chunks": len(relevant_docs),
                "discarded_chunks": (
                    len(documents) - len(relevant_docs)
                )
            })

            # ------------------------------------------
            # Step 3: Generate PDF-based Answer
            # ------------------------------------------

            if relevant_docs:

                print("\nUsing uploaded PDF documents...")

                self.execution_trace.append({
                    "step": "Answer Generation",
                    "source": "PDF",
                    "status": "Success"
                })

                answer = self.generator.generate_answer(
                    question,
                    relevant_docs
                )

                return answer

            # ------------------------------------------
            # Step 4: Rewrite Query
            # ------------------------------------------

            if attempt < self.max_retries:

                rewritten_query = self.rewriter.rewrite_query(
                    current_query
                )

                print("Rewritten Query:", rewritten_query)

                self.execution_trace.append({
                    "step": "Query Rewriting",
                    "original_query": current_query,
                    "rewritten_query": rewritten_query
                })

                # Avoid repeating an identical query
                if (
                    rewritten_query.strip().lower()
                    == current_query.strip().lower()
                ):

                    print("Query unchanged. Stopping retries.")
                    break

                current_query = rewritten_query

        # ----------------------------------------------
        # Step 5: Web Search Fallback
        # ----------------------------------------------

        print("\nNo relevant PDF information found.")
        print("Switching to Tavily Web Search...")

        self.execution_trace.append({
            "step": "Web Search Fallback",
            "source": "Tavily",
            "query": question
        })

        search_results = self.web_search.search(question)

        print("Web results retrieved:", len(search_results))

        self.execution_trace.append({
            "step": "Web Search",
            "source": "Tavily",
            "results_found": len(search_results)
        })

        # ----------------------------------------------
        # Step 6: Generate Web-based Answer
        # ----------------------------------------------

        if search_results:

            print("\nGenerating answer using web sources...")

            self.execution_trace.append({
                "step": "Answer Generation",
                "source": "Web",
                "status": "Success"
            })

            answer = self.web_generator.generate_answer(
                question=question,
                search_results=search_results
            )

            return answer

        # ----------------------------------------------
        # Step 7: Final Fallback
        # ----------------------------------------------

        self.execution_trace.append({
            "step": "Answer Generation",
            "source": "None",
            "status": "No information found"
        })

        return (
            "Sorry, I couldn't find sufficient information "
            "in the uploaded documents or on the web."
        )

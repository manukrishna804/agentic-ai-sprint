
import sys
import uuid
from pathlib import Path

# --------------------------------------------------
# 1. Project Path Configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# --------------------------------------------------
# 2. Imports
# --------------------------------------------------

import streamlit as st

from groq import RateLimitError

from app.ingestion.pdf_loader import extract_pdf_pages
from app.ingestion.chunker import create_chunks
from app.ingestion.embeddings import EmbeddingGenerator

from app.retrieval.vector_store import VectorStore
from app.retrieval.retriever import Retriever

from app.agent.rag_agent import RAGAgent


# --------------------------------------------------
# 3. Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)


# --------------------------------------------------
# 4. Application Header
# --------------------------------------------------

st.title("📚 DocuMind AI")

st.subheader("Agentic Research Assistant")

st.markdown("""
Upload your research papers, ask questions, and receive
intelligent answers using Agentic RAG.

**Features:**
- Semantic Document Retrieval
- Intelligent Document Grading
- Query Rewriting
- Iterative Retrieval
- Tavily Web Search Fallback
- Session-based Temporary Storage
""")


# --------------------------------------------------
# 5. Initialize Session
# --------------------------------------------------

if "session_id" not in st.session_state:

    st.session_state.session_id = str(uuid.uuid4())


if "uploader_key" not in st.session_state:

    st.session_state.uploader_key = 0


# --------------------------------------------------
# 6. Initialize Components
# --------------------------------------------------

@st.cache_resource
def load_embedding_model():

    return EmbeddingGenerator()


if "vector_store" not in st.session_state:

    st.session_state.vector_store = VectorStore(
        session_id=st.session_state.session_id
    )


if "embedding_model" not in st.session_state:

    st.session_state.embedding_model = load_embedding_model()


if "retriever" not in st.session_state:

    st.session_state.retriever = Retriever(
        embedding_model=st.session_state.embedding_model,
        vector_store=st.session_state.vector_store
    )


if "rag_agent" not in st.session_state:

    st.session_state.rag_agent = RAGAgent(
        retriever=st.session_state.retriever
    )


# Retrieve session components

embedding_model = st.session_state.embedding_model

vector_store = st.session_state.vector_store

retriever = st.session_state.retriever

rag_agent = st.session_state.rag_agent


# --------------------------------------------------
# 7. Sidebar - Document Management
# --------------------------------------------------

st.sidebar.title("📂 Document Management")

st.sidebar.caption(
    "Your uploaded documents are stored temporarily "
    "for this browser session."
)


uploaded_files = st.sidebar.file_uploader(
    "Upload PDF Documents",
    type=["pdf"],
    accept_multiple_files=True,
    key=f"pdf_uploader_{st.session_state.uploader_key}"
)


# --------------------------------------------------
# 8. Process Uploaded Documents
# --------------------------------------------------

if st.sidebar.button(
    "📥 Process Documents",
    type="primary",
    use_container_width=True
):

    if not uploaded_files:

        st.sidebar.warning(
            "Please upload at least one PDF."
        )

    else:

        total_chunks = 0

        for uploaded_file in uploaded_files:

            with st.spinner(
                f"Processing {uploaded_file.name}..."
            ):

                try:

                    # Extract PDF pages
                    pages = extract_pdf_pages(
                        uploaded_file.getvalue()
                    )

                    # Create chunks
                    chunks = create_chunks(pages)

                    if not chunks:

                        st.sidebar.warning(
                            f"No extractable text in "
                            f"{uploaded_file.name}"
                        )

                        continue

                    # Generate embeddings
                    texts = [
                        chunk["text"]
                        for chunk in chunks
                    ]

                    embeddings = (
                        embedding_model.generate_embeddings(
                            texts
                        )
                    )

                    # Store in session-specific ChromaDB
                    count = vector_store.add_documents(
                        chunks=chunks,
                        embeddings=embeddings,
                        source_name=uploaded_file.name
                    )

                    total_chunks += count

                    st.sidebar.success(
                        f"{uploaded_file.name}: "
                        f"{count} chunks stored"
                    )

                except Exception as e:

                    st.sidebar.error(
                        f"Error processing "
                        f"{uploaded_file.name}: {e}"
                    )

        st.sidebar.success(
            f"Processing completed. "
            f"Total chunks: {total_chunks}"
        )


# --------------------------------------------------
# 9. Clear Session Documents
# --------------------------------------------------

st.sidebar.divider()

if st.sidebar.button(
    "🗑️ Clear Session Data",
    use_container_width=True
):

    vector_store.clear_documents()

    # Reset uploaded file selection
    st.session_state.uploader_key += 1

    # Clear previous agent execution history
    rag_agent.execution_trace = []

    # Clear previous answer
    st.session_state.pop("last_answer", None)

    st.sidebar.success(
        "All session documents have been deleted."
    )

    st.rerun()


# --------------------------------------------------
# 10. Knowledge Base Statistics
# --------------------------------------------------

st.divider()

st.subheader("📊 Session Knowledge Base")

document_count = vector_store.get_document_count()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Stored Chunks",
    document_count
)

col2.metric(
    "Embedding Model",
    "MiniLM-L6-v2"
)

col3.metric(
    "Agent Retry Limit",
    rag_agent.max_retries
)


# --------------------------------------------------
# 11. Question Answering Interface
# --------------------------------------------------

st.divider()

st.subheader("💬 Ask DocuMind AI")

st.caption(
    "Ask questions about your uploaded documents. "
    "If the documents cannot answer, DocuMind AI "
    "automatically searches the web."
)


question = st.text_input(
    "Enter your question",
    placeholder="What is YOLOv11 and how does it work?"
)


generate_button = st.button(
    "🚀 Generate Answer",
    type="primary"
)


if generate_button:

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        try:

            with st.spinner(
                "DocuMind AI is researching your question..."
            ):

                answer = rag_agent.run(question)

                st.session_state.last_answer = answer

            st.success("Answer generated successfully!")

        except RateLimitError:

            st.error(
                "Groq API rate limit reached. "
                "Please check your Groq usage limits."
            )

        except Exception as e:

            st.error(
                f"An unexpected error occurred: {e}"
            )


# --------------------------------------------------
# 12. Display Final Answer
# --------------------------------------------------

if "last_answer" in st.session_state:

    st.divider()

    st.subheader("🤖 Generated Answer")

    st.markdown(
        st.session_state.last_answer
    )


# --------------------------------------------------
# 13. Agent Execution Trace
# --------------------------------------------------

if rag_agent.execution_trace:

    st.divider()

    st.subheader("⚙️ Agent Activity")

    for index, step in enumerate(
        rag_agent.execution_trace
    ):

        step_name = step["step"]

        with st.expander(
            f"Step {index + 1}: {step_name}",
            expanded=False
        ):

            for key, value in step.items():

                if key != "step":

                    st.write(
                        f"**{key.replace('_', ' ').title()}:**",
                        value
                    )


    # --------------------------------------------------
    # 14. Execution Summary
    # --------------------------------------------------

    st.divider()

    st.subheader("📈 Execution Summary")

    trace = rag_agent.execution_trace

    retrieval_steps = [
        step for step in trace
        if step["step"] == "Document Retrieval"
    ]

    grading_steps = [
        step for step in trace
        if step["step"] == "Document Grading"
    ]

    rewriting_steps = [
        step for step in trace
        if step["step"] == "Query Rewriting"
    ]

    web_steps = [
        step for step in trace
        if step["step"] == "Web Search"
    ]

    pdf_used = any(
        step.get("source") == "PDF"
        for step in trace
        if step["step"] == "Answer Generation"
    )

    web_used = any(
        step.get("source") == "Web"
        for step in trace
        if step["step"] == "Answer Generation"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Retrieval Attempts",
        len(retrieval_steps)
    )

    col2.metric(
        "Relevant Chunks",
        sum(
            step["relevant_chunks"]
            for step in grading_steps
        )
    )

    col3.metric(
        "Query Rewrites",
        len(rewriting_steps)
    )

    col4.metric(
        "Web Results",
        sum(
            step["results_found"]
            for step in web_steps
        )
    )

    if pdf_used:

        st.success(
            "Answer generated using uploaded PDF documents."
        )

    elif web_used:

        st.info(
            "Answer generated using Tavily web search."
        )

    else:

        st.warning(
            "No sufficient information was found."
        )


# --------------------------------------------------
# 15. Session Information
# --------------------------------------------------

with st.sidebar.expander("Session Information"):

    st.write(
        "Session ID:",
        st.session_state.session_id[:12]
    )

    st.write(
        "Storage:",
        "Temporary In-Memory"
    )

    st.write(
        "Stored Chunks:",
        vector_store.get_document_count()
    )

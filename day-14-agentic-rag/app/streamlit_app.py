import sys
from pathlib import Path

# Add project root before importing app modules
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# Now import project modules
import streamlit as st
import os

from app.ingestion.pdf_loader import extract_pdf_pages
from app.ingestion.chunker import create_chunks
from app.ingestion.embeddings import EmbeddingGenerator
from app.retrieval.vector_store import VectorStore
from app.retrieval.retriever import Retriever
from app.retrieval.retriever import Retriever
from app.generation.answer_generator import AnswerGenerator

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)


st.title("📚 DocuMind AI")

st.subheader("Agentic Research Assistant")

st.write(
    "Upload your research papers and ask intelligent "
    "questions using Agentic RAG."
)


# Initialize components

@st.cache_resource
def initialize_components():
    embedding_model = EmbeddingGenerator()
    vector_store = VectorStore()
    retriever = Retriever()
    generator = AnswerGenerator()

    return embedding_model, vector_store, retriever, generator


embedding_model, vector_store, retriever, generator = initialize_components()


# Sidebar

st.sidebar.title("Document Management")

uploaded_files = st.sidebar.file_uploader(

    "Upload PDF Documents",

    type=["pdf"],

    accept_multiple_files=True

)


if uploaded_files:

    if st.sidebar.button("Process Documents"):

        for uploaded_file in uploaded_files:

            with st.spinner(
                f"Processing {uploaded_file.name}..."
            ):

                # Extract PDF

                pages = extract_pdf_pages(
                    uploaded_file.getvalue()
                )

                # Create chunks

                chunks = create_chunks(pages)

                if not chunks:

                    st.warning(
                        f"No extractable text found in {uploaded_file.name}"
                    )

                    continue

                # Generate embeddings

                texts = [
                    chunk["text"]
                    for chunk in chunks
                ]

                embeddings = embedding_model.generate_embeddings(
                    texts
                )

                # Store in ChromaDB

                count = vector_store.add_documents(

                    chunks,

                    embeddings,

                    uploaded_file.name

                )

                st.success(
                    f"{uploaded_file.name}: "
                    f"{count} chunks stored successfully!"
                )


# Database information

st.divider()

st.subheader("📊 Knowledge Base")

document_count = vector_store.get_document_count()

col1, col2 = st.columns(2)

col1.metric(
    "Total Stored Chunks",
    document_count
)

col2.metric(
    "Embedding Model",
    "MiniLM-L6-v2"
)

st.info(
    "Document ingestion completed. "
    "Question answering will be implemented in the next stages."
)
st.divider()

st.subheader("💬 Ask Your Documents")

query = st.text_input(
    "Enter your question",
    placeholder="Ask something about your uploaded PDFs..."
)

top_k = st.slider(
    "Number of relevant chunks",
    min_value=1,
    max_value=10,
    value=5
)

if st.button("Generate Answer"):
    if not query.strip():
        st.warning("Please enter a question.")
    elif vector_store.get_document_count() == 0:
        st.warning("Please upload and process PDF documents first.")
    else:
        with st.spinner("Retrieving information..."):
            retrieved_docs = retriever.retrieve(query, top_k)

        st.write(f"Retrieved {len(retrieved_docs)} relevant chunks.")

        with st.spinner("Generating answer using Groq..."):
            answer = generator.generate_answer(query, retrieved_docs)

        st.markdown("### 🤖 Answer")
        st.write(answer)

        with st.expander("📚 View Retrieved Sources"):
            for index, doc in enumerate(retrieved_docs):
                st.markdown(f"**Source {index + 1}**")
                st.write("Document:", doc["metadata"]["source"])
                st.write("Page:", doc["metadata"]["page_number"])
                st.write("Distance:", round(doc["distance"], 4))
                st.write(doc["text"])
                st.divider()
st.divider()

st.subheader("🔍 Ask Your Documents")

user_query = st.text_input(
    "Enter your question"
)

top_k = st.slider(
    "Number of retrieved chunks",
    min_value=1,
    max_value=10,
    value=5
)


if st.button("Search Documents"):

    if not user_query.strip():

        st.warning("Please enter a question.")

    elif vector_store.get_document_count() == 0:

        st.warning("Please upload and process documents first.")

    else:

        with st.spinner("Searching relevant information..."):

            results = retriever.retrieve(
                query=user_query,
                top_k=top_k
            )

        st.success(
            f"Retrieved {len(results)} relevant chunks."
        )

        for index, result in enumerate(results):

            with st.expander(
                f"Result {index + 1} - {result['metadata']['source']}"
            ):

                st.write(
                    "**Page:**",
                    result["metadata"]["page_number"]
                )

                st.write(
                    "**Cosine Distance:**",
                    round(result["distance"], 4)
                )

                st.write(result["text"])
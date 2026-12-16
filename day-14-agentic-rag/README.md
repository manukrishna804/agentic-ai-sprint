# 📚 DocuMind AI – Agentic Research Assistant

**DocuMind AI** is an Agentic RAG (Retrieval-Augmented Generation) application that allows users to upload research papers and ask questions using natural language.

Unlike traditional RAG systems, DocuMind AI uses an agentic workflow that evaluates retrieved documents, rewrites queries when necessary, performs iterative retrieval, and automatically falls back to web search when uploaded documents cannot provide sufficient information.

The application provides a Streamlit interface with real-time agent execution traces and session-based temporary document storage.

---

## 🚀 Features

### 1. PDF Document Ingestion
- Upload multiple PDF documents.
- Extract text from PDF pages using PyMuPDF.
- Split extracted text into smaller chunks.
- Generate semantic embeddings using SentenceTransformers.

### 2. Semantic Search
- Uses `all-MiniLM-L6-v2` for text embeddings.
- Stores embeddings in ChromaDB.
- Retrieves relevant document chunks using cosine similarity.

### 3. Intelligent Document Grading
- Evaluates retrieved documents against the original question.
- Filters irrelevant document chunks.
- Uses batch grading to reduce unnecessary LLM requests.

### 4. Query Rewriting
- Rewrites queries when retrieved documents are insufficient.
- Improves retrieval by expanding or clarifying the original query.
- Supports iterative retrieval.

### 5. Iterative Retrieval
- Repeats retrieval and document evaluation.
- Uses a configurable retry limit.
- Stops when a useful document is found or retries are exhausted.

### 6. Web Search Fallback
- Integrates Tavily Search.
- Automatically searches the web when uploaded PDFs cannot answer the question.
- Generates answers using retrieved web search results.

### 7. Answer Generation
- Uses Groq-hosted language models.
- Generates answers grounded in uploaded PDF content or web search results.
- Supports separate PDF-based and web-based answer generation.

### 8. Session-Based Temporary Storage
- Uses ChromaDB in-memory storage.
- Maintains separate document collections for browser sessions.
- Prevents documents from being permanently stored on disk.
- Provides a Clear Session Data option.

### 9. Agent Execution Monitoring
- Displays document retrieval attempts.
- Shows document grading results.
- Tracks query rewrites.
- Displays web search activity.
- Provides an execution summary.

---

## 🏗️ Architecture

```text
                  USER
                    |
                    v
             STREAMLIT UI
                    |
          Upload PDF / Ask Question
                    |
          +---------+---------+
          |                   |
          v                   v
     PDF INGESTION       QUESTION INPUT
          |                   |
          v                   v
      PDF LOADER          RAG AGENT
          |                   |
          v                   v
       CHUNKER             RETRIEVER
          |                   |
          v                   v
      EMBEDDINGS         CHROMADB SEARCH
          |                   |
          v                   v
      VECTOR STORE       DOCUMENT GRADER
                              |
                    +---------+---------+
                    |                   |
                 Relevant            Irrelevant
                    |                   |
                    v                   v
              PDF ANSWER           QUERY REWRITER
              GENERATION                |
                    |                   v
                    |              RETRY RETRIEVAL
                    |                   |
                    |             Retry Exhausted
                    |                   |
                    |                   v
                    |              TAVILY SEARCH
                    |                   |
                    |                   v
                    |             WEB ANSWER
                    |              GENERATION
                    |                   |
                    +---------+---------+
                              |
                              v
                       FINAL ANSWER
                              |
                              v
                       STREAMLIT UI
```

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM Provider | Groq |
| Language Model | GPT-OSS 120B (configurable) |
| Embedding Model | SentenceTransformers |
| Embedding Model Name | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| PDF Processing | PyMuPDF |
| Web Search | Tavily |
| Environment Management | python-dotenv |

---

## 📂 Project Structure

```text
day-14-agentic-rag/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── streamlit_app.py
│   │
│   ├── ingestion/
│   │   ├── __init__.py
│   │   ├── pdf_loader.py
│   │   ├── chunker.py
│   │   └── embeddings.py
│   │
│   ├── retrieval/
│   │   ├── __init__.py
│   │   ├── vector_store.py
│   │   └── retriever.py
│   │
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── document_grader.py
│   │   ├── query_rewriter.py
│   │   ├── rag_agent.py
│   │   └── web_search.py
│   │
│   └── generation/
│       ├── __init__.py
│       ├── answer_generator.py
│       └── web_answer_generator.py
│
├── data/
│   ├── uploads/
│   └── vectorstore/
│
├── outputs/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── notes.md
```

*Note: The old persistent vector-store directory is not required by the current in-memory implementation. The `data/` directories may be retained as placeholders or removed if unused.*

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd day-14-agentic-rag
```

### 2. Activate the Virtual Environment

If you already have a parent virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Otherwise, create one:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b

TAVILY_API_KEY=your_tavily_api_key

EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

CHROMA_DB_PATH=./data/vectorstore

MAX_RETRIES=3
```

**API keys:**
- Groq API: https://console.groq.com/keys
- Tavily API: https://app.tavily.com/

Never commit your `.env` file or expose API keys publicly.

### 5. Run the Application

```bash
streamlit run app/streamlit_app.py
```

The application will open in your browser.

---

## 💡 How It Works

### Step 1: Upload Documents

Upload one or more research papers in PDF format.

### Step 2: Document Processing

The application:
1. Extracts text from each PDF.
2. Splits the text into chunks.
3. Generates embeddings.
4. Stores embeddings in the current session's ChromaDB collection.

### Step 3: Ask Questions

Enter a natural-language question.

### Step 4: Agentic Retrieval

The RAG agent:
1. Retrieves relevant document chunks.
2. Evaluates their relevance.
3. Generates an answer if relevant information is found.
4. Rewrites the query and retries retrieval if necessary.
5. Falls back to Tavily web search when document retrieval is unsuccessful.

### Step 5: Answer Generation

The application generates an answer using either:
- Uploaded PDF documents.
- Web search results.

### Step 6: Monitor Agent Activity

View the agent execution trace and summary through the Streamlit interface.

---

## 🧠 Traditional RAG vs Agentic RAG

| Traditional RAG | DocuMind AI |
|---|---|
| Single retrieval cycle | Iterative retrieval |
| Directly uses retrieved chunks | Evaluates document relevance |
| No automatic query rewriting | Query rewriting |
| Limited fallback mechanism | Tavily web search fallback |
| Fixed retrieval workflow | Conditional agent workflow |

---

## 🗑️ Temporary Storage and Privacy

DocuMind AI currently uses ChromaDB's in-memory client.

- Documents are stored temporarily in memory.
- Each Streamlit session has a separate collection.
- Uploaded documents are not persisted in the local vector database.
- Users can clear their current session's document collection.
- In-memory collections disappear when the application process terminates.

**Important:** This is temporary application storage, not a guarantee of complete data erasure from every location. Uploaded file objects and other application state may also exist during the active session.

---

## 🔮 Future Improvements

- Add document-level deletion.
- Implement chat history and conversational memory.
- Add source citations with page numbers.
- Introduce LangGraph for explicit agent workflow orchestration.
- Add response caching.
- Track token usage, API costs and latency.
- Implement RAG evaluation using a benchmark dataset.
- Support DOCX and other document formats.
- Add multi-user authentication.
- Improve PDF table and scanned-document extraction.

---

## 🎯 Project Objective

This project demonstrates how an Agentic RAG system can improve upon conventional retrieval pipelines through intelligent document evaluation, query rewriting, iterative retrieval and external web search.

It was developed as part of a practical Agentic AI learning and placement preparation sprint.

---

## 👨‍💻 Author

**Manu Krishna C K**

B.Tech Information Technology

GitHub: https://github.com/manukrishna804

LinkedIn: https://www.linkedin.com/in/manu-krishna-c-k/

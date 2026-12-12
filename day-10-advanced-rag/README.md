# DocuMind AI

DocuMind AI is an intelligent PDF Question Answering System built using Retrieval-Augmented Generation (RAG). It allows users to upload PDF documents and ask questions based on their content.

## Features

- PDF document upload and text extraction.
- Text chunking using Recursive Character Text Splitter.
- Semantic embeddings using Sentence Transformers.
- Vector storage and similarity search using ChromaDB.
- Context-aware answers using Groq LLM.
- Page-level source citations.
- Token usage, response latency and API cost tracking.
- Interactive React-based chat interface.

## Tech Stack

**Frontend**
- React.js
- Vite
- Axios
- React Markdown

**Backend**
- Python
- FastAPI
- LangChain
- PyPDFLoader

**AI & RAG**
- Sentence Transformers (`all-MiniLM-L6-v2`)
- ChromaDB
- Groq API

## Project Structure

```text
day-09-pdf-rag/
│
├── backend/
│   ├── app/
│   │   ├── generation/
│   │   ├── ingestion/
│   │   │   ├── embedding.py
│   │   │   ├── pdf_loader.py
│   │   │   └── text_splitter.py
│   │   ├── retrieval/
│   │   │   ├── rag_pipeline.py
│   │   │   └── vector_store.py
│   │   └── utils/
│   ├── chroma_db/
│   ├── data/uploads/
│   ├── main.py
│   ├── requirements.txt
│   ├── test_chroma.py
│   ├── test_ingestion.py
│   └── test_rag.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── outputs/
├── notes.md
├── README.md
└── results.csv
```

## Installation and Setup

### Backend

```bash
cd backend

python -m venv .venv
```

Activate the virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_model_name
```

Start the backend:

```bash
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend

npm install
npm run dev
```

## Application Workflow

1. Upload a PDF document.
2. Extract text from the PDF.
3. Split the extracted text into chunks.
4. Generate vector embeddings.
5. Store embeddings in ChromaDB.
6. Retrieve relevant chunks for user questions.
7. Generate context-aware answers using Groq.
8. Display answers with source page citations.

## Project Goal

To build a document-based AI assistant that provides accurate, context-aware answers from uploaded PDF documents with source references and performance metrics.
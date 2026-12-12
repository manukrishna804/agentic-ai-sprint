# DocuMind AI – Development Notes

## Project Overview

A PDF-based RAG application that enables users to interact with documents through natural language questions.

## RAG Pipeline

```text
PDF Upload
    |
PDF Text Extraction
    |
Text Chunking
    |
Embedding Generation
    |
ChromaDB Storage
    |
User Question
    |
Similarity Search
    |
Context Retrieval
    |
Groq LLM
    |
Answer + Page Citations
```

## Configuration

- Embedding Model: `sentence-transformers/all-MiniLM-L6-v2`
- Vector Database: ChromaDB
- LLM Provider: Groq
- Backend Framework: FastAPI
- Frontend Framework: React + Vite

## Important Components

| File | Responsibility |
|---|---|
| `main.py` | FastAPI application and API endpoints |
| `pdf_loader.py` | Extracts text and page information from PDFs |
| `text_splitter.py` | Splits documents into smaller chunks |
| `embedding.py` | Generates vector embeddings |
| `vector_store.py` | Stores and retrieves vectors using ChromaDB |
| `rag_pipeline.py` | Coordinates retrieval and answer generation |
| `test_chroma.py` | Tests ChromaDB functionality |
| `test_ingestion.py` | Tests PDF ingestion |
| `test_rag.py` | Tests the RAG pipeline |

## Performance Metrics

The application tracks:

- PDF processing time
- PDF extraction time
- Text chunking time
- Embedding and storage time
- Retrieval latency
- Generation latency
- Total response latency
- Prompt and completion tokens
- Estimated API cost

## Current Configuration

- Maximum PDF upload size: 20 MB
- Chunk size: 500 characters
- Chunk overlap: 100 characters
- Retrieval count: Top 4 chunks
- Embeddings: 384-dimensional vectors

## Future Improvements

- OCR support for scanned PDFs.
- Support for multiple documents.
- Improved retrieval and reranking.
- Background document processing.
- Persistent document management.
- Evaluation using a 15-question test dataset.
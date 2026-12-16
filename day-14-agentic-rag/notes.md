# DocuMind AI – Technical Implementation Notes

## 1. Project Overview

DocuMind AI is an Agentic Retrieval-Augmented Generation system.

The objective is to improve conventional RAG by introducing intelligent decision-making into the retrieval pipeline.

Instead of directly generating an answer from retrieved chunks, the system evaluates document relevance and decides whether to:
- Generate an answer from uploaded documents.
- Rewrite the query and retry retrieval.
- Perform web search as a fallback.

---

## 2. Core Workflow

```text
User Question
     |
     v
Document Retrieval
     |
     v
Document Grading
     |
     +----------------------+
     |                      |
 Relevant                Irrelevant
     |                      |
     v                      v
Answer Generation      Query Rewriting
     |                      |
     v                      v
Final Answer          Retry Retrieval
                            |
                       Retry Limit
                            |
                            v
                       Tavily Search
                            |
                            v
                      Web Generation
                            |
                            v
                       Final Answer
```

---

## 3. PDF Ingestion

### File: `app/ingestion/pdf_loader.py`

Purpose:
Extract text from uploaded PDF documents.

Library:
`PyMuPDF`

Main function:

```python
extract_pdf_pages(file_bytes)
```

Process:
1. Accept PDF file bytes.
2. Open the PDF using PyMuPDF.
3. Iterate through pages.
4. Extract page text.
5. Store page number and extracted text.
6. Return the extracted pages.

Output structure:

```python
[
    {
        "page_number": 1,
        "text": "Extracted PDF content..."
    }
]
```

---

## 4. Text Chunking

### File: `app/ingestion/chunker.py`

Purpose:
Split large documents into smaller text segments.

Current configuration:

| Parameter | Value |
|---|---:|
| Chunk Size | 500 characters |
| Chunk Overlap | 100 characters |
| Step Size | 400 characters |

Main function:

```python
create_chunks(pages)
```

Why chunking?

- Embedding models have input limits.
- Smaller chunks improve retrieval precision.
- Overlap preserves context between adjacent chunks.

Output structure:

```python
[
    {
        "text": "Document chunk...",
        "page_number": 1,
        "chunk_index": 0
    }
]
```

Note: Current chunking is character-based rather than token-based.

---

## 5. Embedding Generation

### File: `app/ingestion/embeddings.py`

Purpose:
Convert text into numerical vectors.

Model:

```text
sentence-transformers/all-MiniLM-L6-v2
```

Main class:

```python
EmbeddingGenerator
```

Methods:

```python
generate_embeddings(texts)
generate_query_embedding(query)
```

The model generates normalized embeddings.

These vectors represent semantic information and allow similarity-based retrieval.

---

## 6. Vector Database

### File: `app/retrieval/vector_store.py`

Technology:

```text
ChromaDB
```

Current implementation:

```python
chromadb.EphemeralClient()
```

This creates an in-memory ChromaDB client.

Collection configuration:

```python
metadata={
    "hnsw:space": "cosine"
}
```

### Main methods

| Method | Purpose |
|---|---|
| `add_documents()` | Add or update document chunks |
| `search()` | Retrieve similar chunks |
| `get_document_count()` | Count stored chunks |
| `clear_documents()` | Delete current session data |
| `delete_session()` | Delete current session collection |

### Document Metadata

Each stored chunk includes:

```python
{
    "source": "research_paper.pdf",
    "page_number": 1,
    "chunk_index": 0
}
```

A deterministic SHA-256 identifier is generated for each document chunk.

This helps prevent duplicate entries when the same file is processed again.

---

## 7. Retriever

### File: `app/retrieval/retriever.py`

Purpose:
Connect the embedding generator and vector database.

Main class:

```python
Retriever
```

Main method:

```python
retrieve(query, top_k=5)
```

Workflow:

1. Convert the query into an embedding.
2. Pass the embedding to ChromaDB.
3. Retrieve the top five matching chunks.
4. Return text, metadata and similarity distance.

The Retriever accepts externally supplied embedding and vector-store instances so they can be shared with the Streamlit application.

---

## 8. Document Grading

### File: `app/agent/document_grader.py`

Purpose:
Determine whether retrieved document chunks are relevant to the original question.

The LLM evaluates the retrieved documents and classifies them as:

```text
YES – Relevant
NO  – Irrelevant
```

Batch grading is used to evaluate multiple chunks in one LLM request instead of making a separate request for every chunk.

Benefits:
- Reduced API requests.
- Lower latency.
- Reduced unnecessary model usage.

---

## 9. Query Rewriting

### File: `app/agent/query_rewriter.py`

Purpose:
Improve retrieval when the initial query does not return useful documents.

Example:

Original query:

```text
what is yolo
```

Rewritten query:

```text
YOLO (You Only Look Once) object detection algorithm
```

The rewritten query is sent to the Retriever again.

The system also checks whether the rewritten query is identical to the previous query. If it is unchanged, the retry loop stops.

---

## 10. Web Search

### File: `app/agent/web_search.py`

Technology:

```text
Tavily Search API
```

Purpose:
Search external information when uploaded documents cannot answer the question.

The search results contain:

```python
{
    "title": "...",
    "url": "...",
    "content": "..."
}
```

The results are passed to the web answer generator.

---

## 11. Answer Generation

### PDF Answer Generator

File:

```text
app/generation/answer_generator.py
```

Purpose:
Generate answers using relevant PDF chunks.

The prompt instructs the LLM to answer using the supplied context.

### Web Answer Generator

File:

```text
app/generation/web_answer_generator.py
```

Purpose:
Generate answers using Tavily search results.

The generated answer should identify its supporting web sources.

---

## 12. RAG Agent

### File: `app/agent/rag_agent.py`

Purpose:
Coordinate the complete Agentic RAG workflow.

Main class:

```python
RAGAgent
```

Main method:

```python
run(question)
```

### Execution Sequence

1. Receive user question.
2. Retrieve document chunks.
3. Grade retrieved documents.
4. Generate a PDF-based answer if relevant chunks exist.
5. Otherwise, rewrite the query.
6. Repeat retrieval until the retry limit is reached.
7. Perform Tavily web search.
8. Generate a web-based answer.
9. Return the final response.

### Retry Configuration

Defined in `.env`:

```env
MAX_RETRIES=3
```

The current implementation allows:

```text
Initial Retrieval: 1
Maximum Additional Retries: 3
Maximum Retrieval Attempts: 4
```

The execution trace records:
- Document retrieval.
- Document grading.
- Query rewriting.
- Web search fallback.
- Answer generation.

---

## 13. Streamlit Application

### File: `app/streamlit_app.py`

Purpose:
Provide the user interface.

Main features:

- Multiple PDF uploads.
- Document processing.
- Knowledge-base statistics.
- Question-answering interface.
- Generated answers.
- Agent execution trace.
- Execution summary.
- Session data deletion.

### Session Management

A unique session ID is generated using:

```python
uuid.uuid4()
```

The ID is used to create a session-specific VectorStore.

The same VectorStore instance is passed to:

```text
Streamlit
    |
    v
Retriever
    |
    v
RAGAgent
```

This is important because uploaded documents and agent retrieval must use the same collection.

### Temporary Storage

The current implementation uses:

```python
chromadb.EphemeralClient()
```

Consequences:

- No persistent ChromaDB storage.
- Separate collections for different session IDs.
- Data disappears when the application process terminates.
- Clearing the session deletes its current collection.

---

## 14. Environment Configuration

### File: `.env`

```env
GROQ_API_KEY=your_api_key
GROQ_MODEL=openai/gpt-oss-120b

TAVILY_API_KEY=your_api_key

EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

CHROMA_DB_PATH=./data/vectorstore

MAX_RETRIES=3
```

Never commit the actual `.env` file.

The `CHROMA_DB_PATH` variable is retained from the earlier configuration but is not used by the current EphemeralClient-based VectorStore.

---

## 15. Testing Scenarios

### Test A: PDF-Based Retrieval

Upload:

```text
Ecodetect_Research.pdf
```

Question:

```text
What is YOLOv11 and how does it work?
```

Expected workflow:

```text
Document Retrieval
        |
Document Grading
        |
PDF Answer Generation
        |
Final Answer
```

Expected result:

The answer should be generated using relevant uploaded PDF content.

### Test B: Web Search Fallback

Question:

```text
Explain quantum computing and quantum entanglement.
```

Expected workflow:

```text
Document Retrieval
        |
Document Grading
        |
Query Rewriting
        |
Iterative Retrieval
        |
Tavily Web Search
        |
Web Answer Generation
        |
Final Answer
```

Expected result:

The system should use Tavily when the uploaded documents cannot answer the question.

### Test C: Session Deletion

1. Upload a PDF.
2. Process it.
3. Verify that stored chunks are greater than zero.
4. Click Clear Session Data.
5. Verify that stored chunks become zero.
6. Ask the same document-specific question.
7. Verify that the application no longer retrieves the deleted PDF content.

### Test D: Session Isolation

1. Open the application in one browser session.
2. Upload a PDF.
3. Open another independent browser session.
4. Verify that the second session does not access the first session's documents.

---

## 16. Important Technical Considerations

### API Rate Limits

Groq applies request limits based on its service tier and model.

Excessive LLM requests can exhaust the available quota.

Current optimizations:
- Batch document grading.
- Bounded query rewriting.
- Avoid repeated identical query rewrites.

Potential future optimization:
- Cache LLM responses.
- Track requests per question.
- Reduce unnecessary grading calls.

### In-Memory Storage

ChromaDB's EphemeralClient stores collections in memory.

The current session-specific design is suitable for temporary document processing, but it is not persistent storage.

A Streamlit server restart removes the in-memory data.

### PDF Extraction

PyMuPDF extracts text from text-based PDFs.

Scanned PDFs may require OCR support.

### Source Attribution

PDF metadata contains the source filename and page number.

These details can be used to implement more precise source citations in future versions.

---

## 17. Future Development Roadmap

| Priority | Improvement |
|---|---|
| High | Add source citations with page numbers |
| High | Add response caching |
| High | Track latency and token usage |
| Medium | Add document-level deletion |
| Medium | Add conversation history |
| Medium | Integrate LangGraph |
| Medium | Add RAG evaluation |
| Low | Support additional document formats |
| Low | Add user authentication |

---

## 18. Key Learning Outcomes

Through this project, the following concepts are implemented:

- Retrieval-Augmented Generation.
- Semantic embeddings.
- Vector databases.
- Similarity search.
- LLM-based document grading.
- Query rewriting.
- Iterative retrieval.
- Agentic decision-making.
- Web search integration.
- Prompt engineering.
- Session-based state management.
- API rate-limit handling.
- Streamlit application development.

---

**Project:** DocuMind AI – Agentic Research Assistant

**Sprint:** 30-Day Agentic AI Placement Sprint

**Developer:** Manu Krishna C K

# Day 10 -- Advanced RAG: DocuMind AI

Day 10 extends the PDF-based RAG application built on Day 9. The focus
is not simply adding more retrieval components, but evaluating whether
each component improves retrieval quality enough to justify its latency
and cost.

## Objective

Improve the retrieval pipeline through:

-   Chunking experiments
-   Hybrid retrieval using semantic vector search and BM25
-   Reciprocal Rank Fusion (RRF)
-   Query rewriting
-   Cross-Encoder reranking
-   Retrieval evaluation and latency measurement

> **Current status:** Hybrid retrieval, RRF, query rewriting,
> Cross-Encoder reranking, and an initial evaluation workflow are
> implemented. The benchmark below is an initial run on 10 questions
> against a two-page PDF, not a general conclusion about RAG systems.
> BM25-only, query-rewriting on/off, and chunk-size ablations are still
> useful follow-up experiments.

## Application overview

**DocuMind AI** lets a user upload a PDF and ask questions about its
contents. The backend extracts and chunks the document, indexes the
chunks, retrieves relevant context, generates an answer, and returns
source-page information.

### Retrieval and answer flow

1.  **PDF extraction** -- extract text and page information using
    `pdfplumber`.
2.  **Chunking** -- split extracted text into smaller passages for
    retrieval.
3.  **Indexing** -- create embeddings with
    `sentence-transformers/all-MiniLM-L6-v2` and store vectors in
    ChromaDB; prepare a BM25 keyword index.
4.  **Query rewriting** -- improve the user's query before retrieval.
5.  **Candidate retrieval** -- retrieve candidates using vector
    similarity and BM25.
6.  **Rank fusion** -- combine candidate rankings with Reciprocal Rank
    Fusion.
7.  **Reranking** -- use a Cross-Encoder to score and reorder the fused
    candidates.
8.  **Answer generation** -- send the selected context to the configured
    Groq model.
9.  **Response** -- return the answer, source pages, token usage, and
    latency metrics.

### Architecture (high level)

``` text
PDF Upload
   |
   v
Text Extraction (pdfplumber)
   |
   v
Chunking
   |
   +------------------------------+
   |                              |
   v                              v
Embeddings                    BM25 Index
   |                              |
   v                              |
ChromaDB Vector Search            |
   |                              |
   +--------------+---------------+
                  |
                  v
          Reciprocal Rank Fusion
                  |
                  v
          Cross-Encoder Reranker
                  |
                  v
           Retrieved Context
                  |
                  v
          Groq Answer Generation
                  |
                  v
       Answer + Sources + Metrics
```

## Tech stack

  Component           Technology
  ------------------- ---------------------------------------------
  Backend API         FastAPI
  Frontend            React, Vite
  LLM provider        Groq API
  Configured LLM      `qwen/qwen3.8-27b`
  Embeddings          Sentence Transformers -- `all-MiniLM-L6-v2`
  Vector database     ChromaDB
  Keyword retrieval   BM25
  Rank fusion         Reciprocal Rank Fusion
  Reranking           Sentence Transformers Cross-Encoder
  PDF extraction      pdfplumber
  Containerization    Docker

## Repository structure

``` text
day-10-advanced-rag/
├── backend/
│   ├── app/
│   │   ├── generation/
│   │   └── retrieval/
│   ├── evaluation/
│   │   ├── evaluate_retrieval.py
│   │   └── evaluation_dataset.json
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   └── ...
├── README.md
└── notes.md
```

The exact project may contain additional modules and files; this tree
highlights the main Day 10 areas.

## Run locally

### 1. Clone the repository

``` bash
git clone https://github.com/manukrishna804/agentic-ai-sprint.git
cd agentic-ai-sprint/day-10-advanced-rag
```

### 2. Configure the backend

``` bash
cd backend
python -m venv .venv
```

Activate the virtual environment:

**Windows PowerShell**

``` powershell
.venv\Scripts\Activate.ps1
```

**macOS/Linux**

``` bash
source .venv/bin/activate
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

Create a `.env` file in `backend/` using `.env.example` as a guide:

``` env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=qwen/qwen3.8-27b
GROQ_INPUT_COST_PER_MILLION=0.80
GROQ_OUTPUT_COST_PER_MILLION=4.00
```

Do not commit `.env` or API keys. The example pricing values are
configuration inputs for an estimate; verify the provider's current
pricing before using them for financial comparisons.

Start the API:

``` bash
uvicorn main:app --reload
```

Open the FastAPI interactive docs at `http://localhost:8000/docs`.

### 3. Start the frontend

Open another terminal:

``` bash
cd frontend
npm install
npm run dev
```

Use the local URL printed by Vite.

## Retrieval evaluation

The evaluation code is in `backend/evaluation/evaluate_retrieval.py`. It
compares these implemented retrieval configurations:

1.  **Vector only** -- semantic vector retrieval.
2.  **Hybrid + RRF** -- vector and BM25 candidate retrieval, combined
    using RRF.
3.  **Hybrid + RRF + reranking** -- fused candidates are reordered by a
    Cross-Encoder.

The current dataset contains 10 questions about `Fresher_Fullstack.pdf`.
Relevance is currently judged at the page level using the expected page
number in the dataset.

Run the evaluation through the application's evaluation endpoint:

``` http
POST /api/evaluation/run
```

The endpoint requires a valid session and an uploaded document. Upload
the evaluation PDF through the app/API and use that document's active
session before running the evaluation.

### Initial benchmark

**Run details:** 10 questions, `K = 4`, one two-page PDF.

  ---------------------------------------------------------------------------
  Retrieval             Recall@4    Precision@4            MRR        Average
  configuration                                                       latency
  --------------- -------------- -------------- -------------- --------------
  Vector only              1.000          0.750         1.0000       45.50 ms

  Hybrid + RRF             1.000          0.700         1.0000       52.60 ms

  Hybrid + RRF +           1.000          0.725         0.9333      414.07 ms
  reranking                                                    
  ---------------------------------------------------------------------------

### What this initial run suggests

-   All three configurations achieved Recall@4 of 1.0 on this small test
    set.
-   Vector-only retrieval had the highest Precision@4 and the lowest
    measured average latency in this run.
-   Hybrid + RRF did not improve the measured metrics over vector-only
    retrieval on this dataset.
-   Reranking added substantial latency (about 361 ms over the hybrid +
    RRF stage) without improving the measured retrieval metrics in this
    run.
-   These results are specific to the current 10-question, two-page,
    page-level evaluation. They are not sufficient to conclude that
    vector-only retrieval is always better.

### Important evaluation limitations

-   The dataset is small; expand it to at least 30--50 representative
    questions.
-   Page-level relevance is coarse: a relevant page does not necessarily
    mean every chunk from that page is relevant.
-   The current comparison does not yet isolate BM25-only retrieval,
    query rewriting on/off, or different chunk sizes.
-   Record multiple runs where latency variability matters.
-   Validate token-based cost calculations against the provider's
    current pricing. The current cost field should be treated as
    unverified until a non-zero expected value is confirmed end-to-end.

## Next experiments

  -----------------------------------------------------------------------
  Experiment              What to compare         What to record
  ----------------------- ----------------------- -----------------------
  BM25 ablation           BM25-only vs            Recall@K, Precision@K,
                          vector-only             MRR, latency

  Query rewriting         Rewriting enabled vs    Retrieval metrics,
                          disabled                latency, token usage

  Chunk-size sweep        Several chunk sizes and Retrieval metrics,
                          overlaps                indexing time, latency

  Larger evaluation set   30--50+ labeled         Recall@K, Precision@K,
                          questions               MRR

  Cost verification       API token counts and    Estimated cost per
                          configured rates        request and per 100
                                                  requests
  -----------------------------------------------------------------------

Choose the recommended configuration only after comparing retrieval
quality, latency, and estimated cost together.

## Day 10 deliverables

-   [x] Hybrid vector + BM25 retrieval
-   [x] Reciprocal Rank Fusion
-   [x] Query rewriting
-   [x] Cross-Encoder reranking
-   [x] Initial retrieval evaluation
-   [x] Latency comparison
-   [ ] BM25-only ablation
-   [ ] Query rewriting on/off ablation
-   [ ] Chunk-size comparison
-   [ ] Larger labeled evaluation dataset
-   [ ] Verify non-zero token-based cost calculation
-   [ ] Add real-run screenshots/GIF under `outputs/`
-   [ ] Fill `results.csv` with the final measured run

## Links

-   **GitHub:**
    https://github.com/manukrishna804/agentic-ai-sprint/tree/main/day-10-advanced-rag
-   **LinkedIn update:** Add the URL to the published Day 10 post here.

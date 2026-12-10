# Day 8 – Semantic Search with Sentence Transformers & FAISS

## Overview
Implemented a semantic search engine using Sentence Transformers and FAISS to retrieve documents based on meaning rather than exact keyword matching.

## Tech Stack
- Python
- Sentence Transformers
- FAISS
- NumPy
- Pandas
- Matplotlib

## Models Compared
1. `all-MiniLM-L6-v2`
2. `all-mpnet-base-v2`

## Project Structure

```text
day-08-semantic-search/
├── data/
│   ├── documents.json
│   └── queries.json
├── outputs/
├── src/
│   ├── data_loader.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── search.py
│   ├── compare_models.py
│   ├── evaluate_recall.py
│   ├── results_logger.py
│   └── visualize_results.py
├── notes.md
├── README.md
├── requirements.txt
└── results.csv
```

## Implementation
- Loaded documents from JSON.
- Generated text embeddings using Sentence Transformers.
- Created a FAISS vector index.
- Implemented cosine similarity-based semantic search.
- Compared two embedding models.
- Evaluated retrieval performance using Recall@5.
- Automatically stored benchmark results in CSV.
- Created visualization scripts for performance comparison.

## Benchmark Results

| Metric | MiniLM | MPNet |
|---|---:|---:|
| Embedding Dimensions | 384 | 768 |
| Index Size | 22.5 KB | 45 KB |
| Indexing Time | 0.3163 sec | 0.5208 sec |
| Search Latency | 0.3377 ms | 0.1279 ms |
| Recall@5 | 93.75% | 100% |

*Results are from one benchmark run on a dataset of 15 documents and 8 evaluation queries.*

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run semantic search:

```bash
python src/search.py
```

Compare models:

```bash
python src/compare_models.py
```

Evaluate Recall@5 and generate CSV:

```bash
python src/evaluate_recall.py
```

Generate benchmark charts:

```bash
python src/visualize_results.py
```

## Key Learning Outcomes
- Understanding text embeddings.
- Semantic similarity and cosine similarity.
- Vector indexing using FAISS.
- Comparing embedding models.
- Evaluating retrieval quality using Recall@5.
- Measuring indexing time, search latency and index size.
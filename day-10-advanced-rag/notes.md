# Day 10 Notes -- Advanced RAG

## 1. Today's focus

Day 10 is about improving and evaluating a RAG retrieval pipeline. The
main lesson is that adding retrieval stages is not automatically an
improvement. Each stage should be tested for its effect on retrieval
quality, latency, and cost.

The Day 10 plan focuses on chunk size, hybrid BM25 + vector retrieval,
reranking, and query rewriting. The required proof is an ablation table
and a recommended setup based on measured trade-offs.

## 2. Concepts in my own words

### Chunking

Chunking means splitting a long document into smaller text passages
before embedding and indexing it. Retrieval works on these passages
rather than searching the entire document as one large block.

Chunk size and overlap affect what information stays together:

-   Very small chunks can lose context.
-   Very large chunks can contain unrelated information and make
    retrieval less focused.
-   Overlap can preserve information that crosses chunk boundaries, but
    too much overlap creates redundant chunks.

A useful chunking setup should be selected by testing it on a labeled
question set.

### Semantic vector search

The embedding model converts text into numerical vectors. A query is
embedded into the same vector space, and the vector database retrieves
chunks that are close to the query vector.

This is useful when the question and document use different words but
express similar meaning.

In this project, the embedding model is
`sentence-transformers/all-MiniLM-L6-v2`, and ChromaDB stores and
searches the vectors.

### BM25 keyword search

BM25 is a keyword-based ranking method. It scores documents based on
query-term matches, with weighting for term frequency and how common a
term is across the collection.

BM25 can be useful for exact terms such as names, technologies,
identifiers, or domain-specific phrases. It complements semantic search,
which focuses on meaning rather than exact word overlap.

### Hybrid search

Hybrid search combines semantic vector retrieval with keyword retrieval
such as BM25.

The idea is to use both strengths:

-   Vector search can find semantically related passages.
-   BM25 can find passages containing important exact terms.

Hybrid search is not guaranteed to outperform either method on every
dataset. Its value must be measured.

### Reciprocal Rank Fusion (RRF)

RRF combines ranked result lists from different retrieval systems.
Instead of directly comparing their raw scores, it uses each result's
position in its list.

A common RRF scoring form is:

``` text
RRF_score(document) = Σ 1 / (k + rank(document))
```

Here, `rank(document)` is the document's position in a result list and
`k` is a smoothing constant. A document ranked highly by multiple
retrievers can receive a stronger fused score.

### Query rewriting

Query rewriting transforms the user's original question into a
retrieval-friendly query. It can make an unclear or conversational
question more explicit before searching the index.

For example:

``` text
Original: "What tools do they use?"
Rewritten: "Which technologies, frameworks, and tools are mentioned in the job description?"
```

The rewritten query should preserve the user's intent. A rewrite can
also introduce latency and extra LLM tokens, so it should be evaluated
against retrieval with rewriting disabled.

### Cross-Encoder reranking

A Cross-Encoder takes a query and a candidate passage together and
produces a relevance score. The retrieved candidates can then be sorted
using these scores.

A common two-stage retrieval design is:

1.  A fast retriever fetches a larger candidate set.
2.  A Cross-Encoder reranks those candidates more carefully.

Reranking may improve ordering, but it costs additional compute and
latency. It should be retained only when the measured quality
improvement justifies that cost.

## 3. DocuMind AI Day 10 pipeline

``` text
User question
     |
     v
Query rewriting
     |
     v
+-------------------------+
|                         |
v                         v
Vector retrieval       BM25 retrieval
|                         |
+------------+------------+
             |
             v
      Reciprocal Rank Fusion
             |
             v
      Cross-Encoder reranking
             |
             v
       Selected PDF chunks
             |
             v
       Groq answer generation
             |
             v
     Answer + source pages
```

The application also reports retrieval/generation/total latency and
token usage. The estimated cost calculation still needs end-to-end
verification before treating its value as reliable.

## 4. Evaluation concepts

### Recall@K

Recall@K measures how many of the known relevant items are present among
the top K retrieved results.

``` text
Recall@K = relevant items retrieved in top K / total relevant items
```

Higher recall means fewer relevant items are missed.

### Precision@K

Precision@K measures how many of the top K retrieved results are
relevant.

``` text
Precision@K = relevant items in top K / K
```

Higher precision means fewer irrelevant items appear in the retrieved
results.

### Mean Reciprocal Rank (MRR)

MRR measures how highly the first relevant result appears.

``` text
Reciprocal Rank = 1 / rank of first relevant result
MRR = average reciprocal rank across all questions
```

A first relevant result at rank 1 gives a reciprocal rank of 1.0. A
first relevant result at rank 2 gives 0.5.

### Latency

Latency is the time taken by a stage or the complete request. For this
project, retrieval, fusion, reranking, generation, and total request
time are useful measurements.

A technique that improves ranking slightly but adds substantial latency
may not be the best choice for the application.

### Ablation study

An ablation study changes or removes one component at a time to
understand its contribution.

For Day 10, useful comparisons include:

-   Vector-only vs BM25-only vs hybrid.
-   Hybrid without RRF vs hybrid with RRF.
-   Query rewriting disabled vs enabled.
-   Reranking disabled vs enabled.
-   Different chunk sizes and overlap values.

Keep the dataset, questions, and evaluation settings consistent between
comparisons.

## 5. Initial experiment results

**Evaluation set:** 10 questions\
**Document:** `Fresher_Fullstack.pdf` (2 pages)\
**K:** 4\
**Relevance definition:** expected page number in the evaluation
dataset.

  Configuration                Recall@4   Precision@4      MRR   Average latency
  -------------------------- ---------- ------------- -------- -----------------
  Vector only                     1.000         0.750   1.0000          45.50 ms
  Hybrid + RRF                    1.000         0.700   1.0000          52.60 ms
  Hybrid + RRF + reranking        1.000         0.725   0.9333         414.07 ms

### Interpretation

In this initial experiment, all configurations retrieved at least one
chunk from the expected relevant page within the top four results for
every question, which explains the Recall@4 score of 1.0.

Vector-only retrieval had the best Precision@4 and lowest average
latency in this particular test. Hybrid + RRF did not improve the
measured scores. Adding reranking increased average latency
considerably, without improving the measured metrics.

This is an observation about this small test, not a universal rule. The
dataset has only 10 questions and uses page-level relevance, which is a
coarse measure of chunk relevance.

## 6. What is implemented and what remains

### Implemented

-   Vector retrieval with ChromaDB and Sentence Transformers.
-   BM25 keyword retrieval.
-   Hybrid candidate retrieval.
-   Reciprocal Rank Fusion.
-   Query rewriting.
-   Cross-Encoder reranking.
-   Evaluation of vector-only, hybrid + RRF, and hybrid + RRF +
    reranking.
-   Recall@K, Precision@K, MRR, and latency reporting.
-   Token usage reporting.

### Remaining experiments

1.  Add a BM25-only baseline.
2.  Compare hybrid retrieval with and without RRF if the raw hybrid path
    is available.
3.  Compare query rewriting on and off.
4.  Test multiple chunk sizes and overlap values.
5.  Increase the evaluation dataset to at least 30--50 questions.
6.  Verify the cost calculation returns the expected non-zero estimate
    for known token counts.
7.  Record final results in `results.csv` and capture a real application
    run in `outputs/`.

## 7. Day 10 self-check question

**Why does reranking help after the first retrieval?**

The first retrieval stage is designed to find a set of potentially
relevant candidates efficiently. It may not place the most useful
passage at the top because vector search and keyword search use their
own scoring methods.

A reranker examines each candidate together with the query and assigns a
more query-specific relevance score. It can therefore reorder the
candidate list so that the most relevant passages appear earlier.

Reranking is a second-stage ranking process, not a replacement for
candidate retrieval. It can improve ranking quality, but it adds compute
time. It should be used when evaluation shows that the improvement is
worth the extra latency and cost.

## 8. Interview explanation

"In Day 10, I improved my DocuMind AI PDF RAG application by
implementing hybrid retrieval using semantic vector search and BM25. I
used Reciprocal Rank Fusion to combine their ranked results, added query
rewriting to make retrieval queries clearer, and used a Cross-Encoder to
rerank retrieved chunks. I also built an evaluation workflow using
Recall@K, Precision@K, MRR, and latency. My initial 10-question
experiment showed that more complex retrieval did not automatically
improve results, which helped me understand why RAG systems need
ablation studies and measured trade-offs."

## 9. Key takeaway

**A more complex RAG pipeline is not automatically a better RAG
pipeline.** Keep a component only when experiments show that its quality
improvement justifies its added latency and cost.

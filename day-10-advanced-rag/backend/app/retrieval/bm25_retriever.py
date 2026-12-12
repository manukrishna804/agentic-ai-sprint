import re
from threading import RLock

from rank_bm25 import BM25Okapi


# Store BM25 indexes separately for each document.
_bm25_indexes = {}

_lock = RLock()


def tokenize(text: str):
    """
    Convert text into lowercase tokens.
    """
    return re.findall(r"\b\w+\b", text.lower())


def add_to_bm25_index(chunks):
    """
    Create an in-memory BM25 index for a document.
    """

    if not chunks:
        return 0

    document_id = chunks[0].metadata["document_id"]

    documents = [
        chunk.page_content
        for chunk in chunks
    ]

    tokenized_documents = [
        tokenize(text)
        for text in documents
    ]

    if not any(tokenized_documents):
        return 0

    bm25 = BM25Okapi(tokenized_documents)

    with _lock:
        _bm25_indexes[document_id] = {
            "bm25": bm25,
            "chunks": chunks
        }

    print(f"BM25 index created for document: {document_id}")

    return len(chunks)


def search_bm25(
    question: str,
    document_id: str,
    k: int = 4
):
    """
    Retrieve relevant chunks using BM25 keyword matching.
    """

    query_tokens = tokenize(question)

    if not query_tokens:
        return []

    with _lock:
        index_data = _bm25_indexes.get(document_id)

    if index_data is None:
        return []

    bm25 = index_data["bm25"]
    chunks = index_data["chunks"]

    scores = bm25.get_scores(query_tokens)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )

    results = []

    for index in ranked_indices[:k]:

        if scores[index] <= 0:
            continue

        chunk = chunks[index]

        results.append({
            "content": chunk.page_content,
            "metadata": chunk.metadata,
            "bm25_score": float(scores[index])
        })

    return results


def delete_bm25_index(document_id: str):
    """
    Remove a document's BM25 index from memory.
    """

    with _lock:
        removed = _bm25_indexes.pop(document_id, None)

    if removed:
        print(f"Deleted BM25 index: {document_id}")

    return removed is not None
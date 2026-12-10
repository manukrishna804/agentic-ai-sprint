import faiss
import numpy as np

# Sample embeddings (5 documents, 4 dimensions)
embeddings = np.array([
    [0.1, 0.2, 0.3, 0.4],
    [0.2, 0.3, 0.4, 0.5],
    [0.8, 0.1, 0.2, 0.3],
    [0.9, 0.2, 0.1, 0.1],
    [0.3, 0.4, 0.5, 0.6]
], dtype="float32")

# Normalize embeddings for cosine similarity
faiss.normalize_L2(embeddings)

# Get embedding dimensions
dimension = embeddings.shape[1]

# Create FAISS index
index = faiss.IndexFlatIP(dimension)

# Add embeddings to index
index.add(embeddings)

print("FAISS index created successfully!")

print("Total vectors stored:", index.ntotal)

print("Embedding dimensions:", dimension)
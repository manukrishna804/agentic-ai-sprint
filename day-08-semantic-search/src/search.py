import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Prepare document collection
documents = [
    "Python is a popular programming language.",
    "Machine learning enables computers to learn from data.",
    "Deep learning uses artificial neural networks.",
    "Cybersecurity protects computer systems from digital attacks.",
    "Natural language processing helps computers understand human language.",
    "Data science involves analysing and interpreting complex data.",
    "Web development involves building websites and web applications.",
    "Cloud computing provides computing services over the internet.",
    "Computer networks connect multiple devices for communication.",
    "Database management involves storing and retrieving information."
]

# 3. Generate document embeddings
document_embeddings = model.encode(
    documents,
    convert_to_numpy=True
)

# Convert to float32
document_embeddings = document_embeddings.astype("float32")

# 4. Normalize embeddings
faiss.normalize_L2(document_embeddings)

# 5. Create FAISS index
dimension = document_embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

# 6. Add document embeddings
index.add(document_embeddings)

print("FAISS index created!")
print("Total documents:", index.ntotal)

# 7. Get user query
query = "How can computers understand human language?"

# 8. Generate query embedding
query_embedding = model.encode(
    [query],
    convert_to_numpy=True
).astype("float32")

# 9. Normalize query embedding
faiss.normalize_L2(query_embedding)

# 10. Search top 3 results
top_k = 3

scores, indices = index.search(query_embedding, top_k)

# 11. Display results
print("\nUser Query:", query)

print("\nTop 3 Search Results:\n")

for rank, (score, idx) in enumerate(
    zip(scores[0], indices[0]), start=1
):
    print(f"Rank {rank}")
    print("Document:", documents[idx])
    print("Similarity Score:", round(float(score), 4))
    print("-" * 50)
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Sample sentences
sentences = [
    "I love programming in Python.",
    "Python is my favourite programming language.",
    "I enjoy playing cricket."
]

# Generate embeddings
embeddings = model.encode(sentences)

# Calculate cosine similarity
similarity_matrix = cosine_similarity(embeddings)

# Display similarity results
print("Cosine Similarity Matrix:\n")

print(similarity_matrix)

print("\nSentence 1 vs Sentence 2:")
print(similarity_matrix[0][1])

print("\nSentence 1 vs Sentence 3:")
print(similarity_matrix[0][2])
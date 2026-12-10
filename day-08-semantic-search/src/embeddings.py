from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Sample sentences
sentences = [
    "Python is a programming language.",
    "Machine learning enables computers to learn.",
    "Deep learning uses neural networks.",
    "Cybersecurity protects computer systems.",
    "Natural language processing helps computers understand text."
]

# Generate embeddings
embeddings = model.encode(sentences)

# Display results
print("Number of sentences:", len(sentences))

print("Embedding shape:", embeddings.shape)

print("\nFirst sentence:")
print(sentences[0])

print("\nFirst sentence embedding:")
print(embeddings[0])

print("\nEmbedding dimensions:", len(embeddings[0]))
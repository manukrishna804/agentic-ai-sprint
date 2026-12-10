from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"


def load_embedding_model(model_name=MODEL_NAME):
    """Load and return the Sentence Transformer model."""
    model = SentenceTransformer(model_name)
    return model


def generate_embeddings(texts, model):
    """Convert a list of texts into numerical embeddings."""
    embeddings = model.encode(
        texts,
        convert_to_numpy=True
    )

    return embeddings.astype("float32")


if __name__ == "__main__":

    model = load_embedding_model()

    sentences = [
        "Python is a programming language.",
        "Machine learning enables computers to learn."
    ]

    embeddings = generate_embeddings(sentences, model)

    print("Embeddings generated successfully!")
    print("Number of sentences:", len(sentences))
    print("Embedding shape:", embeddings.shape)
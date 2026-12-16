import os
from dotenv import load_dotenv
load_dotenv(override=True)


class Settings:

    # Groq
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-20b"
    )

    # Tavily
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

    # Embeddings
    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    # ChromaDB
    CHROMA_DB_PATH = os.getenv(
        "CHROMA_DB_PATH",
        "./data/vectorstore"
    )

    # Agent
    MAX_RETRIES = int(os.getenv("MAX_RETRIES", "3"))


settings = Settings()


def validate_config():

    if not settings.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing in .env")

    print("Configuration loaded successfully!")

    print(f"Groq Model: {settings.GROQ_MODEL}")

    print(f"Embedding Model: {settings.EMBEDDING_MODEL}")

    print(f"Max Retries: {settings.MAX_RETRIES}")

    print(
        "Tavily:",
        "Configured" if settings.TAVILY_API_KEY else "Not configured"
    )
import os
from dotenv import load_dotenv
from crewai import LLM


# Load environment variables
load_dotenv()

# Validate API key
if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY not found in .env file!")


# Configure Groq LLM
llm = LLM(
    model="groq/openai/gpt-oss-20b",
    temperature=0.2
)
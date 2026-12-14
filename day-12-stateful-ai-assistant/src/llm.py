import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Get API configuration
API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL")

if not API_KEY:
    raise ValueError("Groq API key not found!")

# Initialize Groq LLM
llm = ChatGroq(
    model=MODEL_NAME,
    api_key=API_KEY,
    temperature=0.3,
    max_tokens=250
)


def get_response(prompt):

    response = llm.invoke(prompt)

    return response.content
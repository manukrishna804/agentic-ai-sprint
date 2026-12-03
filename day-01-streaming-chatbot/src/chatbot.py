import os
from dotenv import load_dotenv

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")
gemini_key = os.getenv("GEMINI_API_KEY")

print("Groq API Key Loaded:", bool(groq_key))
print("Gemini API Key Loaded:", bool(gemini_key))
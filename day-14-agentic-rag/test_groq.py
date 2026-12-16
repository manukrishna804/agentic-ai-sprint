from app.config import settings
from langchain_groq import ChatGroq

llm = ChatGroq(
    model=settings.GROQ_MODEL,
    api_key=settings.GROQ_API_KEY,
    temperature=0
)

try:
    response = llm.invoke("Reply with only: API working")
    print("SUCCESS:", response.content)

except Exception as e:
    print("ERROR:", type(e).__name__)
    print(e)
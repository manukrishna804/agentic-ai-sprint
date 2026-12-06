import os
from dotenv import load_dotenv
from tavily import TavilyClient

# Load environment variables
load_dotenv()

API_KEY = os.getenv("TAVILY_API_KEY")

if not API_KEY:
    print("Tavily API key not found!")
    exit()

try:
    # Initialize Tavily client
    client = TavilyClient(api_key=API_KEY)

    # Perform a test search
    response = client.search(
        query="Latest developments in Agentic AI",
        max_results=3
    )

    print("\nTavily API Working Successfully!")

    for index, result in enumerate(response["results"], start=1):

        print(f"\nResult {index}")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Content:", result["content"][:200])

except Exception as error:
    print("Tavily API Error:", error)

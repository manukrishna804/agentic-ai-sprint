from src.tools import web_search

result = web_search("Latest developments in Agentic AI")

print("\nWeb Search Results")
print("-----------------")

for item in result.get("results", []):
    print("\nTitle:", item["title"])
    print("URL:", item["url"])
    print("Content:", item["content"][:200])
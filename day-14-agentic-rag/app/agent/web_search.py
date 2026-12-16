from tavily import TavilyClient
from app.config import settings


class WebSearch:

    def __init__(self):

        self.client = TavilyClient(
            api_key=settings.TAVILY_API_KEY
        )

    def search(self, query):

        if not settings.TAVILY_API_KEY:
            raise ValueError("TAVILY_API_KEY is missing")

        response = self.client.search(
            query=query,
            search_depth="basic",
            max_results=5
        )

        results = []

        for item in response.get("results", []):

            results.append({
                "title": item.get("title"),
                "url": item.get("url"),
                "content": item.get("content")
            })

        return results
import os
import requests
from dotenv import load_dotenv
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from tavily import TavilyClient

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
def get_weather(city: str):

    if not OPENWEATHER_API_KEY:
        return {"error": "Weather API key not configured"}

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 200:

            data = response.json()

            return {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "condition": data["weather"][0]["description"],
                "wind_speed": data["wind"]["speed"]
            }

        elif response.status_code == 404:
            return {"error": f"City '{city}' not found"}

        else:
            return {"error": f"Weather API error: {response.status_code}"}

    except requests.exceptions.RequestException as error:
        return {"error": str(error)}
def get_datetime(query_type: str, date: str = None):

    timezone = ZoneInfo("Asia/Kolkata")
    now = datetime.now(timezone)

    if query_type == "current":

        return {
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%I:%M:%S %p"),
            "day": now.strftime("%A"),
            "timezone": "Asia/Kolkata"
        }

    elif query_type == "day":

        if not date:
            return {"error": "Please provide a date"}

        try:
            given_date = datetime.strptime(date, "%Y-%m-%d")

            return {
                "date": date,
                "day": given_date.strftime("%A")
            }

        except ValueError:
            return {"error": "Invalid date format. Use YYYY-MM-DD"}

    elif query_type == "days_until":

        if not date:
            return {"error": "Please provide a target date"}

        try:
            target_date = datetime.strptime(date, "%Y-%m-%d").date()

            difference = (target_date - now.date()).days

            return {
                "target_date": date,
                "days_remaining": difference
            }

        except ValueError:
            return {"error": "Invalid date format. Use YYYY-MM-DD"}

    else:
        return {"error": "Unsupported query type"}
def web_search(query: str):
    if not TAVILY_API_KEY:
        return {"error": "Tavily API key not configured"}

    try:
        client = TavilyClient(api_key=TAVILY_API_KEY)

        response = client.search(
            query=query,
            max_results=3
        )

        results = []

        for result in response["results"]:
            results.append({
                "title": result["title"],
                "url": result["url"],
                "content": result["content"]
            })

        return {"results": results}

    except Exception as error:
        return {"error": str(error)}
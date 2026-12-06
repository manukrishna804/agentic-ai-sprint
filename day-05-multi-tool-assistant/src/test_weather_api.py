import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Check API key
if not API_KEY:
    print("API key not found!")
    exit()

# Test city
city = "Palakkad"

# API endpoint
url = "https://api.openweathermap.org/data/2.5/weather"

# Request parameters
params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
}

try:
    response = requests.get(url, params=params, timeout=10)

    print("Status Code:", response.status_code)

    if response.status_code == 200:

        data = response.json()

        print("\nWeather API Working Successfully!")

        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Feels Like:", data["main"]["feels_like"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])
        print("Wind Speed:", data["wind"]["speed"], "m/s")

    else:
        print("API Error:", response.json())

except requests.exceptions.RequestException as error:
    print("Connection Error:", error)

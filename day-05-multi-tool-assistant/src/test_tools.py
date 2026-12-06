from src.tools import get_weather

result = get_weather("Palakkad")

print("\nWeather Information")
print("-------------------")

for key, value in result.items():
    print(f"{key}: {value}")
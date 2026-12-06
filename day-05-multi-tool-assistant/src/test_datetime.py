from src.tools import get_datetime

print("\n1. Current Date and Time")
print(get_datetime("current"))

print("\n2. Day of Christmas 2026")
print(get_datetime("day", "2026-12-25"))

print("\n3. Days Until New Year 2027")
print(get_datetime("days_until", "2027-01-01"))
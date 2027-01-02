from browser_agent.reflector import reflect_on_task

instruction = (
    "Extract book titles and prices from the website."
)

browser_content = """
Book: A Light in the Attic
Price: £51.77
Availability: In stock

Book: Tipping the Velvet
Price: £53.74
Availability: In stock
"""

result = reflect_on_task(
    instruction,
    browser_content
)

print("\n========== AI REFLECTION ==========")

print("Completed:", result["completed"])
print("Reason:", result["reason"])
print("Next Action:", result["next_action"])
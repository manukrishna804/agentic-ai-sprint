from browser_agent.agent import run_agent

url = "https://quotes.toscrape.com"

instruction = """
Extract all quotes and their authors from the homepage.
Return the fields quote and author.
"""

result = run_agent(url, instruction)

print("\n========== FINAL AGENT RESULT ==========")

print("Status:", result["status"])
print("Iterations:", result["iterations"])

if result["status"] == "completed":

    print("\nExtracted Data:")

    print(result["extracted_data"])
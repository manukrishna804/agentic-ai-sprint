from react_engine import run_react_agent


query = """
Find the year Python was first released.
Then calculate how many years ago that was
using the current year.
"""

result = run_react_agent(query, max_steps=8)


print("\n\n========== AGENT SUMMARY ==========")

print("Query:", result["query"])

print("Final Answer:", result["final_answer"])

print("Total Steps:", result["total_steps"])

print("Total Tokens:", result["total_tokens"])

print("Total Latency:", result["total_latency"], "seconds")

print("Success:", result["success"])
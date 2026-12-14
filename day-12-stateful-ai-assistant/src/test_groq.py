from llm import llm

response = llm.invoke(
    "Explain what an AI agent is in simple terms."
)

print("\n========== GROQ RESPONSE ==========\n")

print(response.content)

print("\n========== TOKEN USAGE ==========\n")

print(response.usage_metadata)
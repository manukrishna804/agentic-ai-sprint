from llm import get_llm_response


messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant. Be concise."
    },
    {
        "role": "user",
        "content": "Reply exactly: Groq connection successful."
    }
]


result = get_llm_response(messages)


print("\n--- GROQ RESPONSE ---")
print(result["content"])

print("\n--- TOKEN USAGE ---")
print(result["usage"])

print("\n--- LATENCY ---")
print(result["latency_seconds"], "seconds")

print("\n--- MODEL ---")
print(result["model"])
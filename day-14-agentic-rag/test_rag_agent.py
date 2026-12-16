from app.agent.rag_agent import RAGAgent

agent = RAGAgent()

question = input("\nAsk DocuMind AI: ")

print("\n========== DOCUMIND AI ==========\n")

answer = agent.run(question)
print("\n========== EXECUTION TRACE ==========\n")

for step in agent.execution_trace:
    print(step)

print("\n========== FINAL ANSWER ==========\n")

print(answer)

print("\n==================================")
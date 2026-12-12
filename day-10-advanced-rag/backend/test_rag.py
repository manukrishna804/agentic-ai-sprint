from app.retrieval.rag_pipeline import answer_question


print("\n========== DOCUMIND AI ==========\n")

question = input("Ask a question about your PDF: ")

result = answer_question(question)


print("\n========== ANSWER ==========\n")

print(result["answer"])


print("\n========== SOURCES ==========\n")

for source in result["sources"]:

    print("File:", source["filename"])

    print("Page:", source["page_number"])

    print("Content:", source["content"][:200])

    print("----------------------------")


print("\n========== PERFORMANCE ==========\n")

for metric, value in result["metrics"].items():

    print(f"{metric}: {value}")
import json
import os

def load_documents():

    file_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "documents.json"
    )

    with open(file_path, "r", encoding="utf-8") as file:
        documents = json.load(file)

    return documents


if __name__ == "__main__":

    documents = load_documents()

    print("Total documents loaded:", len(documents))

    print("\nFirst document:")

    print(documents[0])
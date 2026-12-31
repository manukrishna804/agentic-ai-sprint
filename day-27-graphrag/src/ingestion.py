from src.llm_extractor import extract_knowledge
from src.graph_storage import store_knowledge_graph


def ingest_text(text):

    if not text or not text.strip():
        raise ValueError("Please provide some text.")

    print("Extracting entities and relationships...")

    knowledge = extract_knowledge(text)

    print("Entities extracted:", len(knowledge["entities"]))
    print("Relationships extracted:", len(knowledge["relationships"]))

    print("Storing knowledge in Neo4j...")

    store_knowledge_graph(knowledge)

    return {
        "entities": knowledge["entities"],
        "relationships": knowledge["relationships"],
        "entity_count": len(knowledge["entities"]),
        "relationship_count": len(knowledge["relationships"])
    }
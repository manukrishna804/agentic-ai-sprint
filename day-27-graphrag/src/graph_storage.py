from src.database import Neo4jConnection


def store_knowledge_graph(knowledge):
    db = Neo4jConnection()

    try:
        db.verify_connection()

        # Store entities
        for entity in knowledge["entities"]:
            query = """
            MERGE (n:Entity {name: $name})
            SET n.type = $type
            """
            db.execute_query(query, {
                "name": entity["name"],
                "type": entity["type"]
            })

        # Store relationships
        for relationship in knowledge["relationships"]:
            query = """
            MATCH (source:Entity {name: $source})
            MATCH (target:Entity {name: $target})
            MERGE (source)-[:RELATED_TO {type: $relation}]->(target)
            """
            db.execute_query(query, {
                "source": relationship["source"],
                "target": relationship["target"],
                "relation": relationship["relation"]
            })

        print("Knowledge successfully stored in Neo4j!")

    finally:
        db.close()
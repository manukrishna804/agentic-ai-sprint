from src.database import Neo4jConnection


def create_knowledge_graph():

    db = Neo4jConnection()

    try:
        db.verify_connection()

        query = """
        // Create people
        MERGE (manu:Person {name: "Manu"})
        MERGE (anu:Person {name: "Anu"})

        // Create projects
        MERGE (alpha:Project {name: "Project Alpha"})
        MERGE (beta:Project {name: "Project Beta"})

        // Create technologies
        MERGE (python:Technology {name: "Python"})
        MERGE (langgraph:Technology {name: "LangGraph"})
        MERGE (fastapi:Technology {name: "FastAPI"})

        // Create roles
        MERGE (ai:Role {name: "AI Engineer"})
        MERGE (backend:Role {name: "Backend Engineer"})

        // Create relationships
        MERGE (manu)-[:WORKS_ON]->(alpha)
        MERGE (anu)-[:WORKS_ON]->(beta)

        MERGE (manu)-[:HAS_ROLE]->(ai)
        MERGE (anu)-[:HAS_ROLE]->(backend)

        MERGE (alpha)-[:USES]->(python)
        MERGE (alpha)-[:USES]->(langgraph)

        MERGE (beta)-[:USES]->(python)
        MERGE (beta)-[:USES]->(fastapi)

        RETURN "Knowledge graph created successfully!" AS message
        """

        result = db.execute_query(query)

        print(result)

    finally:
        db.close()


if __name__ == "__main__":
    create_knowledge_graph()
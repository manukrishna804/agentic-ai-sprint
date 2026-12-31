from src.database import Neo4jConnection

db = Neo4jConnection()

try:
    db.verify_connection()

    result = db.execute_query(
        "RETURN 'KnowledgeGraph AI' AS project"
    )

    print("Query Result:", result)

finally:
    db.close()
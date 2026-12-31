import os
from groq import Groq
from dotenv import load_dotenv
from src.database import Neo4jConnection

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def retrieve_graph_context(question):

    db = Neo4jConnection()

    try:
        query = """
        MATCH (n:Entity)
        WHERE toLower($question) CONTAINS toLower(n.name)

        OPTIONAL MATCH path = (n)-[*1..2]-(connected:Entity)

        WITH collect(DISTINCT path) AS paths

        UNWIND paths AS p

        WITH DISTINCT relationships(p) AS rels

        UNWIND rels AS r

        RETURN DISTINCT
            startNode(r).name AS source,
            startNode(r).type AS source_type,
            r.type AS relationship,
            endNode(r).name AS target,
            endNode(r).type AS target_type
        """

        results = db.execute_query(
            query,
            {"question": question}
        )

        context = []

        for item in results:
            context.append(
                f"{item['source']} ({item['source_type']}) "
                f"--[{item['relationship']}]--> "
                f"{item['target']} ({item['target_type']})"
            )

        return "\n".join(context)

    finally:
        db.close()
def ask_graphrag(question):

    context = retrieve_graph_context(question)

    if not context.strip():
        return "I couldn't find relevant information in the knowledge graph."

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": f"""
You are a GraphRAG knowledge assistant.

Answer the user's question using only the provided graph context.

If the information is unavailable, say so clearly.

Knowledge Graph Context:
{context}
"""
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
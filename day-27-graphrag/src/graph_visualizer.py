from pyvis.network import Network
from src.database import Neo4jConnection


def generate_graph():

    db = Neo4jConnection()

    try:
        query = """
        MATCH (a)-[r]->(b)
        RETURN
            a.name AS source,
            labels(a) AS source_labels,
            r.type AS relationship,
            b.name AS target,
            labels(b) AS target_labels
        """

        results = db.execute_query(query)

        net = Network(
            height="600px",
            width="100%",
            directed=True,
            bgcolor="#0E1117",
            font_color="white"
        )

        added_nodes = set()

        for item in results:

            source = item["source"]
            target = item["target"]

            if source not in added_nodes:
                net.add_node(
                    source,
                    label=source,
                    title=str(item["source_labels"])
                )
                added_nodes.add(source)

            if target not in added_nodes:
                net.add_node(
                    target,
                    label=target,
                    title=str(item["target_labels"])
                )
                added_nodes.add(target)

            net.add_edge(
                source,
                target,
                label=item["relationship"],
                arrows="to"
            )

        net.save_graph("knowledge_graph.html")

        return "knowledge_graph.html"

    finally:
        db.close()
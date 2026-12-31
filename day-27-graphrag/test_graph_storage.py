from src.llm_extractor import extract_knowledge
from src.graph_storage import store_knowledge_graph

sample_text = """
Manu is an AI Engineer working on Project Alpha.
Project Alpha uses Python and LangGraph.
Anu is a Backend Engineer working on Project Beta.
Project Beta uses Python and FastAPI.
"""

print("Extracting knowledge...")

knowledge = extract_knowledge(sample_text)

print("Storing knowledge in Neo4j...")

store_knowledge_graph(knowledge)

print("Pipeline completed successfully!")
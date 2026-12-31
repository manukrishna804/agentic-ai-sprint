import streamlit as st
import streamlit.components.v1 as components

from src.ingestion import ingest_text
from src.graphrag_engine import ask_graphrag
from src.graph_visualizer import generate_graph


st.set_page_config(
    page_title="KnowledgeGraph AI",
    page_icon="🧠",
    layout="wide"
)


st.title("🧠 KnowledgeGraph AI")
st.caption(
    "Dynamic GraphRAG Assistant | "
    "Powered by Neo4j, Groq and Streamlit"
)

st.divider()


# Sidebar
with st.sidebar:
    st.title("About")
    st.write(
        "Build your own knowledge graph from text "
        "and ask questions using GraphRAG."
    )

    st.markdown("---")

    st.markdown("### Technologies")
    st.markdown("""
    - Python
    - Neo4j
    - Groq LLM
    - Streamlit
    - PyVis
    """)


# Application tabs
ingest_tab, chat_tab, graph_tab = st.tabs([
    "📥 Add Knowledge",
    "💬 Ask Questions",
    "🕸️ Knowledge Graph"
])


# -----------------------------------
# TAB 1: Knowledge Ingestion
# -----------------------------------

with ingest_tab:

    st.subheader("Add Knowledge to Your Graph")

    st.write(
        "Enter any information below. "
        "The AI will extract entities and relationships "
        "and automatically store them in Neo4j."
    )

    text = st.text_area(
        "Enter your knowledge",
        height=220,
        placeholder="Example: Elon Musk founded SpaceX in 2002..."
    )

    if st.button("Process & Store Knowledge", type="primary"):

        if text.strip():

            with st.spinner("Extracting and storing knowledge..."):

                try:
                    result = ingest_text(text)

                    st.success("Knowledge successfully stored!")
                    st.session_state["refresh_graph"] = True

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Entities Extracted",
                        result["entity_count"]
                    )

                    col2.metric(
                        "Relationships Extracted",
                        result["relationship_count"]
                    )

                    st.markdown("### Extracted Entities")
                    st.json(result["entities"])

                    st.markdown("### Extracted Relationships")
                    st.json(result["relationships"])

                except Exception as e:
                    st.error(f"Ingestion failed: {e}")

        else:
            st.warning("Please enter some text first.")


# -----------------------------------
# TAB 2: GraphRAG Chat
# -----------------------------------

with chat_tab:

    st.subheader("Ask Your Knowledge Graph")

    st.write(
        "Ask questions about the information "
        "you have stored in Neo4j."
    )

    question = st.text_input(
        "Your question",
        placeholder="What technology does Falcon 9 use?"
    )

    if st.button("Generate Answer", type="primary"):

        if question.strip():

            with st.spinner("Retrieving graph context..."):

                try:
                    answer = ask_graphrag(question)

                    st.markdown("### 💡 Answer")
                    st.markdown(answer)

                except Exception as e:
                    st.error(f"Question answering failed: {e}")

        else:
            st.warning("Please enter a question.")


# -----------------------------------
# TAB 3: Graph Visualization
# -----------------------------------

# -----------------------------------
# TAB 3: Graph Visualization
# -----------------------------------

with graph_tab:

    st.subheader("Knowledge Graph Explorer")

    st.write(
        "Explore all entities and relationships "
        "currently stored in your Neo4j database."
    )

    if st.button("Refresh Knowledge Graph", type="primary"):
        st.session_state["refresh_graph"] = True

    if st.session_state.get("refresh_graph", False):

        with st.spinner("Updating knowledge graph..."):

            try:
                graph_file = generate_graph()

                with open(graph_file, "r", encoding="utf-8") as file:
                    graph_html = file.read()

                components.html(
                    graph_html,
                    height=700,
                    scrolling=True
                )

                st.session_state["refresh_graph"] = False

            except Exception as e:
                st.error(f"Visualization failed: {e}")
# Footer
st.divider()

st.markdown(
    "<div style='text-align:center; color:gray;'>"
    "KnowledgeGraph AI | Dynamic GraphRAG Assistant"
    "</div>",
    unsafe_allow_html=True
)
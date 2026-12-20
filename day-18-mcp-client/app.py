import asyncio
import streamlit as st

from src.agent.llm_agent import MCPAgent


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MCP AI Assistant",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main-title {
    font-size: 2.5rem;
    font-weight: 700;
    text-align: center;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #888888;
    margin-bottom: 30px;
}

.stChatMessage {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# INITIALIZE SESSION STATE
# ==========================================

if "agent" not in st.session_state:
    st.session_state.agent = MCPAgent()

if "initialized" not in st.session_state:
    st.session_state.initialized = False

if "messages" not in st.session_state:
    st.session_state.messages = []


# ==========================================
# INITIALIZE MCP AGENT
# ==========================================

async def initialize_agent():

    await st.session_state.agent.initialize()


# ==========================================
# PROCESS USER QUERY
# ==========================================

async def process_query(query):

    response = await st.session_state.agent.run(query)

    return response


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🤖 MCP Assistant")

    st.markdown("---")

    st.subheader("Connected Servers")

    st.success("🐙 GitHub MCP")

    st.success("📋 Productivity MCP")

    st.markdown("---")

    st.subheader("Agent Information")

    st.write("**LLM:** Groq")

    st.write("**Model:** openai/gpt-oss-120b")

    st.write("**Tools:** 9 selected")

    st.write("**Memory:** Conversation history")

    st.markdown("---")

    if st.button("🗑️ Clear Conversation", use_container_width=True):

        st.session_state.messages = []

        st.session_state.agent.conversation_history = []

        st.rerun()


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🤖 MCP AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'An intelligent assistant powered by GitHub MCP, '
    'Productivity MCP and Groq LLM'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# INITIALIZATION STATUS
# ==========================================

if not st.session_state.initialized:

    with st.spinner("Connecting to MCP servers..."):

        try:

            asyncio.run(initialize_agent())

            st.session_state.initialized = True

            st.success("MCP servers connected successfully!")

        except Exception as error:

            st.error(f"Initialization failed: {error}")

            st.stop()


# ==========================================
# WELCOME MESSAGE
# ==========================================

if not st.session_state.messages:

    st.info(
        "👋 Welcome! I can interact with your GitHub "
        "repositories and manage your productivity tasks."
    )

    st.markdown("### Try asking:")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        **🐙 GitHub Operations**

        - Find my Agentic AI Sprint repository.
        - Show me its README file.
        - Search for my repositories.
        """)

    with col2:

        st.markdown("""
        **📋 Productivity Operations**

        - Show my pending tasks.
        - Show my productivity statistics.
        - Greet me.
        """)


# ==========================================
# DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==========================================
# CHAT INPUT
# ==========================================

user_query = st.chat_input(
    "Ask something about GitHub or your tasks..."
)


if user_query:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    with st.chat_message("user"):

        st.markdown(user_query)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Thinking and executing MCP tools..."):

            try:

                response = asyncio.run(
                    process_query(user_query)
                )

                if response:

                    st.markdown(response)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response
                    })

                else:

                    st.warning("No response generated.")

            except Exception as error:

                st.error(f"Agent error: {error}")
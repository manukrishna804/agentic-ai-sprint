
import streamlit as st
import sys
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from src.optimization.execution_tracker import get_execution_history
from src.optimization.agentops_engine import agentops_call

st.set_page_config(
    page_title="AgentOps AI Playground",
    page_icon="🤖",
    layout="wide"
)

# ==========================================
# HEADER
# ==========================================

st.title("🚀 AgentOps AI Playground")

st.markdown(
    "An interactive AI agent platform with intelligent model routing, "
    "response caching and real-time execution monitoring."
)

st.divider()

# ==========================================
# AI PLAYGROUND
# ==========================================

st.markdown("## 💬 Ask Your AI Agent")

question = st.text_area(
    "Enter your question:",
    placeholder="Example: Explain how multi-agent systems work...",
    height=120
)

if st.button("🚀 Run Agent", type="primary"):

    if not question.strip():

        st.warning("Please enter a question first.")

    else:

        with st.spinner("AgentOps is processing your request..."):

            try:
                result = agentops_call(question.strip())
                st.session_state["last_result"] = result

            except Exception as e:
                st.error(f"Execution failed: {e}")

# ==========================================
# DISPLAY AGENT RESPONSE
# ==========================================

if "last_result" in st.session_state:

    result = st.session_state["last_result"]

    st.divider()

    st.markdown("## 📝 Agent Response")

    st.write(result["answer"])

    st.markdown("### 📊 Execution Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Selected Model", result["model"])
    col2.metric("Cache Status", result["cache_status"])
    col3.metric("Latency", f'{result["latency"]:.4f}s')
    col4.metric("Complexity", result["complexity"])

    col5, col6 = st.columns(2)

    col5.metric("Input Tokens", result["input_tokens"])
    col6.metric("Output Tokens", result["output_tokens"])

    if result["cache_status"] == "HIT":
        st.success("Response retrieved from cache!")

    else:
        st.info("New response generated using the selected LLM.")

# ==========================================
# EXECUTION ANALYTICS
# ==========================================

st.divider()

st.title("📊 Live Execution Analytics")

history = get_execution_history()

if history:

    history_df = pd.DataFrame(history)

    history_df["execution_time"] = pd.to_datetime(
        history_df["execution_time"]
    )

    # ==========================================
    # INTERACTIVE FILTERS
    # ==========================================

    st.markdown("### 🔍 Filter Executions")

    col1, col2, col3 = st.columns(3)

    with col1:

        cache_filter = st.selectbox(
            "Cache Status",
            ["All", "HIT", "MISS"]
        )

    with col2:

        available_models = ["All"] + sorted(
            history_df["model"].dropna().unique().tolist()
        )

        model_filter = st.selectbox(
            "Model",
            available_models
        )

    with col3:

        complexity_options = ["All"] + sorted(
            history_df["complexity"].dropna().unique().tolist()
        )

        complexity_filter = st.selectbox(
            "Complexity",
            complexity_options
        )

    # ==========================================
    # APPLY FILTERS
    # ==========================================

    filtered_df = history_df.copy()

    if cache_filter != "All":

        filtered_df = filtered_df[
            filtered_df["cache_status"] == cache_filter
        ]

    if model_filter != "All":

        filtered_df = filtered_df[
            filtered_df["model"] == model_filter
        ]

    if complexity_filter != "All":

        filtered_df = filtered_df[
            filtered_df["complexity"] == complexity_filter
        ]

    st.caption(
        f"Showing {len(filtered_df)} of {len(history_df)} executions"
    )

    st.divider()

    # ==========================================
    # CHECK FILTER RESULTS
    # ==========================================

    if not filtered_df.empty:

        # ==========================================
        # KPI METRICS
        # ==========================================

        st.markdown("### 📈 Performance Overview")

        total_executions = len(filtered_df)

        cache_hits = (
            filtered_df["cache_status"] == "HIT"
        ).sum()

        cache_misses = (
            filtered_df["cache_status"] == "MISS"
        ).sum()

        cache_hit_rate = (
            cache_hits / total_executions
        ) * 100

        avg_latency = filtered_df["latency"].mean()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Executions",
            total_executions
        )

        col2.metric(
            "Cache Hits",
            int(cache_hits)
        )

        col3.metric(
            "Cache Hit Rate",
            f"{cache_hit_rate:.2f}%"
        )

        col4.metric(
            "Average Latency",
            f"{avg_latency:.4f}s"
        )

        st.divider()

        # ==========================================
        # LATENCY ANALYSIS
        # ==========================================

        st.subheader("⚡ Execution Latency")

        latency_fig = px.line(
            filtered_df.sort_values("id"),
            x="id",
            y="latency",
            markers=True,
            title="Execution Latency Over Time",
            labels={
                "id": "Execution ID",
                "latency": "Latency (seconds)"
            }
        )

        st.plotly_chart(
            latency_fig,
            use_container_width=True
        )

        # ==========================================
        # CACHE ANALYSIS
        # ==========================================

        st.subheader("💾 Cache Performance")

        cache_data = (
            filtered_df["cache_status"]
            .value_counts()
            .reset_index()
        )

        cache_data.columns = ["Cache Status", "Count"]

        cache_fig = px.pie(
            cache_data,
            names="Cache Status",
            values="Count",
            hole=0.45,
            title="Cache HIT vs MISS Distribution"
        )

        st.plotly_chart(
            cache_fig,
            use_container_width=True
        )

        # ==========================================
        # MODEL USAGE
        # ==========================================

        st.subheader("🤖 Model Usage")

        model_data = (
            filtered_df["model"]
            .value_counts()
            .reset_index()
        )

        model_data.columns = ["Model", "Executions"]

        model_fig = px.bar(
            model_data,
            x="Model",
            y="Executions",
            title="Model Selection Distribution"
        )

        st.plotly_chart(
            model_fig,
            use_container_width=True
        )

        # ==========================================
        # TOKEN CONSUMPTION
        # ==========================================

        st.subheader("🔢 Token Consumption")

        token_data = filtered_df.sort_values("id").melt(
            id_vars=["id"],
            value_vars=["input_tokens", "output_tokens"],
            var_name="Token Type",
            value_name="Tokens"
        )

        token_fig = px.bar(
            token_data,
            x="id",
            y="Tokens",
            color="Token Type",
            barmode="group",
            title="Token Usage Per Execution",
            labels={
                "id": "Execution ID",
                "Tokens": "Token Count"
            }
        )

        st.plotly_chart(
            token_fig,
            use_container_width=True
        )

        # ==========================================
        # EXECUTION HISTORY
        # ==========================================

        st.subheader("📋 Execution History")

        st.dataframe(
            filtered_df.sort_values(
                "id",
                ascending=False
            ),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning(
            "No executions match the selected filters. "
            "Try changing your filter selections."
        )

else:

    st.info(
        "No execution history available. "
        "Run an agent query to generate analytics."
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AgentOps | AI Agent Monitoring & Optimization Platform"
)

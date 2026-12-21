import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AgentOps Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("🚀 AgentOps")
st.subheader("AI Agent Monitoring & Optimization Platform")

st.markdown(
    "Monitor prompt optimization, token consumption, "
    "latency and answer quality."
)

# Load benchmark data
performance = pd.read_csv(
    "outputs/optimization_benchmark.csv"
)

quality = pd.read_csv(
    "outputs/quality_benchmark.csv"
)

df = performance.merge(quality, on="question")

# Calculate metrics
token_reduction = df["token_reduction_percent"].mean()
latency_reduction = df["latency_reduction_percent"].mean()
baseline_quality = df["baseline_quality"].mean()
optimized_quality = df["optimized_quality"].mean()

# KPI section
st.markdown("## 📈 Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Token Reduction",
    f"{token_reduction:.2f}%"
)

col2.metric(
    "Latency Reduction",
    f"{latency_reduction:.2f}%"
)

col3.metric(
    "Baseline Quality",
    f"{baseline_quality:.2f}/5"
)

col4.metric(
    "Optimized Quality",
    f"{optimized_quality:.2f}/5",
    delta=f"{optimized_quality - baseline_quality:.2f}"
)

st.divider()

# Token comparison
st.markdown("## 🔢 Token Usage Comparison")

token_data = df.melt(
    id_vars=["question"],
    value_vars=[
        "baseline_total_tokens",
        "optimized_total_tokens"
    ],
    var_name="Prompt Type",
    value_name="Total Tokens"
)

fig1 = px.bar(
    token_data,
    x="question",
    y="Total Tokens",
    color="Prompt Type",
    barmode="group",
    title="Baseline vs Optimized Token Usage"
)

st.plotly_chart(fig1, use_container_width=True)

# Latency comparison
st.markdown("## ⚡ Latency Comparison")

latency_data = df.melt(
    id_vars=["question"],
    value_vars=[
        "baseline_latency",
        "optimized_latency"
    ],
    var_name="Prompt Type",
    value_name="Latency (seconds)"
)

fig2 = px.bar(
    latency_data,
    x="question",
    y="Latency (seconds)",
    color="Prompt Type",
    barmode="group",
    title="Baseline vs Optimized Latency"
)

st.plotly_chart(fig2, use_container_width=True)

# Quality comparison
st.markdown("## 🎯 Answer Quality")

quality_data = df.melt(
    id_vars=["question"],
    value_vars=[
        "baseline_quality",
        "optimized_quality"
    ],
    var_name="Prompt Type",
    value_name="Quality Score"
)

fig3 = px.bar(
    quality_data,
    x="question",
    y="Quality Score",
    color="Prompt Type",
    barmode="group",
    title="Baseline vs Optimized Answer Quality"
)

fig3.update_yaxes(range=[0, 5])

st.plotly_chart(fig3, use_container_width=True)

# Detailed results
st.markdown("## 📋 Detailed Benchmark Results")

st.dataframe(df, use_container_width=True)

st.success("AgentOps benchmark dashboard loaded successfully!")
# ==========================================
# CACHE PERFORMANCE
# ==========================================

st.divider()

st.markdown("## ⚡ Cache Performance")

cache_df = pd.read_csv(
    "outputs/cache_benchmark.csv"
)

avg_cache_reduction = (
    cache_df["latency_reduction_percent"].mean()
)

col1, col2 = st.columns(2)

col1.metric(
    "Average Cache Latency Reduction",
    f"{avg_cache_reduction:.2f}%"
)

col2.metric(
    "Cache Tests",
    len(cache_df)
)

fig4 = px.bar(
    cache_df,
    x="question",
    y="latency_reduction_percent",
    title="Cache Latency Reduction by Question",
    labels={
        "latency_reduction_percent": "Latency Reduction (%)",
        "question": "Question"
    }
)

st.plotly_chart(fig4, use_container_width=True)


# ==========================================
# MODEL PERFORMANCE
# ==========================================

st.divider()

st.markdown("## 🤖 Model Performance Comparison")

model_df = pd.read_csv(
    "outputs/model_benchmark.csv"
)

model_summary = (
    model_df.groupby("model")["latency"]
    .mean()
    .reset_index()
)

fig5 = px.bar(
    model_summary,
    x="model",
    y="latency",
    title="Average Model Latency",
    labels={
        "model": "Model",
        "latency": "Average Latency (seconds)"
    }
)

st.plotly_chart(fig5, use_container_width=True)

st.markdown("### Model Benchmark Data")

st.dataframe(
    model_df,
    use_container_width=True
)
# ==========================================
# AGENTOPS OPTIMIZATION SUMMARY
# ==========================================

st.divider()

st.markdown("## 🏆 AgentOps Optimization Summary")

summary = pd.DataFrame({
    "Optimization": [
        "Prompt Optimization",
        "Response Caching",
        "Model Routing"
    ],
    "Implementation": [
        "Shorter prompts",
        "SQLite response cache",
        "Complexity-based model selection"
    ],
    "Measured Result": [
        "53.12% average token reduction",
        "92.57% average cache latency reduction",
        "GPT-OSS-20B was faster in our small benchmark"
    ],
    "Status": [
        "Implemented",
        "Implemented",
        "Implemented"
    ]
})

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

st.success(
    "AgentOps successfully combines observability, "
    "evaluation, prompt optimization, caching and model routing."
)

function MetricsPanel({ metrics }) {

    const metricCards = [
        {
            title: "Retrieval Latency",
            value: metrics?.retrieval_latency_ms,
            unit: "ms",
            description: "Time taken to retrieve relevant chunks",
            icon: "🔍",
        },
        {
            title: "Generation Latency",
            value: metrics?.generation_latency_ms,
            unit: "ms",
            description: "Time taken by Groq to generate the answer",
            icon: "⚡",
        },
        {
            title: "Total Latency",
            value: metrics?.total_latency_ms,
            unit: "ms",
            description: "Total question-answering time",
            icon: "⏱️",
        },
        {
            title: "Total Tokens",
            value: metrics?.total_tokens,
            unit: "tokens",
            description: "Total tokens consumed by the LLM",
            icon: "🧠",
        },
    ];

    const estimatedCost = metrics?.estimated_cost_usd;

    return (

        <div className="metrics-card">

            <div className="section-heading">
                <h3>Performance Overview</h3>
                <p>Real-time RAG pipeline performance.</p>
            </div>

            <div className="metrics-grid">

                {metricCards.map((metric, index) => (

                    <div className="metric-item" key={index}>

                        <div className="metric-top">
                            <span>{metric.title}</span>
                            <span>{metric.icon}</span>
                        </div>

                        <h2>
                            {metric.value !== undefined &&
                            metric.value !== null
                                ? metric.value.toLocaleString()
                                : "--"}

                            {metric.value !== undefined &&
                            metric.value !== null && (
                                <small> {metric.unit}</small>
                            )}
                        </h2>

                        <p>{metric.description}</p>

                    </div>

                ))}

                {/* API Cost Card */}

                <div className="metric-item cost-item">

                    <div className="metric-top">
                        <span>Estimated API Cost</span>
                        <span>💰</span>
                    </div>

                    <h2>
                        {estimatedCost !== undefined &&
                        estimatedCost !== null
                            ? `$${Number(estimatedCost).toFixed(8)}`
                            : "--"}
                    </h2>

                    <p>Estimated Groq generation cost per answer</p>

                </div>

            </div>

            {/* Token Breakdown */}

            <div className="token-breakdown">

                <h4>Token Usage Breakdown</h4>

                <div className="token-row">
                    <span>Prompt Tokens</span>
                    <strong>
                        {metrics?.prompt_tokens ?? "--"}
                    </strong>
                </div>

                <div className="token-row">
                    <span>Completion Tokens</span>
                    <strong>
                        {metrics?.completion_tokens ?? "--"}
                    </strong>
                </div>

            </div>

        </div>

    );
}

export default MetricsPanel;

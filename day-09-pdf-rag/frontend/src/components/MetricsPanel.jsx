function MetricsPanel({ metrics }) {

    const items = [
        {
            label: "Retrieval Latency",
            value: metrics?.retrieval_latency_ms
                ? `${metrics.retrieval_latency_ms} ms`
                : "--"
        },
        {
            label: "Generation Latency",
            value: metrics?.generation_latency_ms
                ? `${metrics.generation_latency_ms} ms`
                : "--"
        },
        {
            label: "Total Latency",
            value: metrics?.total_latency_ms
                ? `${metrics.total_latency_ms} ms`
                : "--"
        },
        {
            label: "Total Tokens",
            value: metrics?.total_tokens ?? "--"
        }
    ];

    return (

        <div className="metrics-section">

            <div className="section-heading">
                <h3>Performance Overview</h3>
                <p>Real-time RAG pipeline performance.</p>
            </div>

            <div className="metrics-grid">

                {items.map((item) => (

                    <div className="metric-card" key={item.label}>

                        <p>{item.label}</p>

                        <h2>{item.value}</h2>

                    </div>

                ))}

            </div>

        </div>
    );
}

export default MetricsPanel;
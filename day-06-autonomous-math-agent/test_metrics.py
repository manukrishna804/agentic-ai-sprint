from src.metrics import AgentMetrics

metrics = AgentMetrics()


# Simulate three Groq API calls
class MockUsage:

    def __init__(self, prompt, completion, total):

        self.prompt_tokens = prompt
        self.completion_tokens = completion
        self.total_tokens = total


metrics.record_llm_call(
    MockUsage(407, 100, 507),
    0.85
)

metrics.record_llm_call(
    MockUsage(450, 80, 530),
    0.92
)

metrics.record_llm_call(
    MockUsage(500, 50, 550),
    0.78
)

metrics.record_tool_call()
metrics.record_tool_call()


print("\nMETRICS SUMMARY")

for key, value in metrics.get_summary().items():

    print(f"{key}: {value}")
class AgentMetrics:

    # Groq Qwen 3.8 27B pricing (USD per million tokens)
    INPUT_PRICE = 0.80
    OUTPUT_PRICE = 4.00

    def __init__(self):

        self.llm_calls = 0

        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_tokens = 0

        self.total_latency = 0.0

        self.tool_calls = 0

        self.call_history = []

        self.total_cost = 0.0

    def record_llm_call(self, usage, latency):

        input_tokens = usage.prompt_tokens
        output_tokens = usage.completion_tokens
        total_tokens = usage.total_tokens

        cost = (
            (input_tokens * self.INPUT_PRICE / 1_000_000)
            +
            (output_tokens * self.OUTPUT_PRICE / 1_000_000)
        )

        self.llm_calls += 1

        self.total_input_tokens += input_tokens
        self.total_output_tokens += output_tokens
        self.total_tokens += total_tokens

        self.total_latency += latency

        self.total_cost += cost

        self.call_history.append({
            "call": self.llm_calls,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
            "latency": latency,
            "cost": cost
        })

    def record_tool_call(self):

        self.tool_calls += 1

    def get_summary(self):

        return {
            "llm_calls": self.llm_calls,
            "tool_calls": self.tool_calls,
            "input_tokens": self.total_input_tokens,
            "output_tokens": self.total_output_tokens,
            "total_tokens": self.total_tokens,
            "total_latency": self.total_latency,
            "total_cost": self.total_cost
        }
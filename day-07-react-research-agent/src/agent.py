from react_engine import run_react_agent


class ReActAgent:

    def __init__(self, max_steps=8):
        self.max_steps = max_steps

    def run(self, query):

        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        result = run_react_agent(
            user_query=query,
            max_steps=self.max_steps
        )

        return result
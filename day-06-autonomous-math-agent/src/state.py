from datetime import datetime


class AgentState:

    def __init__(self, user_query):

        self.user_query = user_query

        # Stores observations from tool execution
        self.observations = []

        # Stores every action selected by the planner
        self.execution_history = []

        # Tracks the number of agent steps
        self.steps = 0

        # Tracks completion status
        self.finished = False

        # Stores the final answer
        self.final_answer = None

        # Tracks execution start time
        self.start_time = datetime.now()

    def add_observation(self, observation):

        self.observations.append(observation)

    def add_history(self, action):

        self.execution_history.append(action)

    def increment_step(self):

        self.steps += 1

    def finish(self, answer):

        self.finished = True
        self.final_answer = answer
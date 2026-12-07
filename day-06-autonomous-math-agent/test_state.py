from src.state import AgentState


state = AgentState(
    "Calculate 15% of the average of 100, 200 and 300."
)

state.increment_step()

state.add_history({
    "action": "statistics",
    "operation": "mean"
})

state.add_observation({
    "action": "statistics",
    "result": 200
})

print("User Query:", state.user_query)
print("Steps:", state.steps)
print("History:", state.execution_history)
print("Observations:", state.observations)

state.finish(30)

print("Finished:", state.finished)
print("Final Answer:", state.final_answer)
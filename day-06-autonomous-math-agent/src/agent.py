from src.planner import get_next_action
from src.executor import execute_action
from src.state import AgentState

from rich.console import Console
from rich.panel import Panel

console = Console()

MAX_STEPS = 8


def run_agent(user_query):

    state = AgentState(user_query)

    # Store previously executed actions
    previous_actions = []

    console.print(
        Panel(
            user_query,
            title="Autonomous Math Agent",
            border_style="cyan"
        )
    )

    # Main autonomous agent loop
    while not state.finished and state.steps < MAX_STEPS:

        state.increment_step()

        console.print(
            f"\n[bold yellow]Step {state.steps}[/bold yellow]"
        )

        try:

            # 1. Ask Groq planner for the next action
            action_data, usage = get_next_action(
                user_query=state.user_query,
                observations=state.observations
            )

            console.print("\n[cyan]Planner Decision:[/cyan]")
            console.print(action_data)

            # 2. Detect repeated actions
            current_action = action_data.get("action")
            current_parameters = action_data.get("parameters", {})

            action_signature = (
                current_action,
                str(sorted(current_parameters.items()))
            )

            if current_action != "finish":

                if action_signature in previous_actions:

                    console.print(
                        "[bold red]Repeated action detected! Stopping agent.[/bold red]"
                    )

                    break

                previous_actions.append(action_signature)

            # 3. Store action in execution history
            state.add_history(action_data)

            # 4. Execute the selected action
            result = execute_action(action_data)

            console.print("\n[green]Execution Result:[/green]")
            console.print(result)

            # 5. Check whether the agent has finished
            if result["status"] == "finished":

                state.finish(result["result"])

                console.print(
                    Panel(
                        str(state.final_answer),
                        title="Final Answer",
                        border_style="green"
                    )
                )

                break

            # 6. Store execution observation
            observation = {
                "step": state.steps,
                "action": action_data,
                "result": result["result"]
            }

            state.add_observation(observation)

        except Exception as error:

            console.print(
                f"\n[bold red]Execution Error: {error}[/bold red]"
            )

            break

    # 7. Check stopping conditions
    if not state.finished:

        if state.steps >= MAX_STEPS:

            console.print(
                "[bold red]Maximum step limit reached![/bold red]"
            )

        else:

            console.print(
                "[bold red]Agent stopped before completion.[/bold red]"
            )

    # 8. Display execution summary
    console.print("\n[bold cyan]Execution Summary[/bold cyan]")

    console.print(f"Total Steps: {state.steps}")

    console.print(
        f"Total Tool Observations: {len(state.observations)}"
    )

    console.print(
        f"Execution Status: {'Completed' if state.finished else 'Stopped'}"
    )

    if state.finished:

        console.print(
            f"Final Answer: {state.final_answer}"
        )

    return state
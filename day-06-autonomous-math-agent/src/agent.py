import time

from src.planner import get_next_action
from src.executor import execute_action
from src.state import AgentState
from src.metrics import AgentMetrics
from src.logger import save_result
from rich.console import Console
from rich.panel import Panel

console = Console()
    
MAX_STEPS = 15


def run_agent(user_query):

    state = AgentState(user_query)
    metrics = AgentMetrics()

    previous_actions = []

    console.print(
        Panel(
            user_query,
            title="Autonomous Math Agent",
            border_style="cyan"
        )
    )

    # Main autonomous loop
    while not state.finished and state.steps < MAX_STEPS:

        state.increment_step()

        console.print(
            f"\n[bold yellow]Step {state.steps}[/bold yellow]"
        )

        try:

            # 1. Ask Groq planner for the next action
            start_time = time.perf_counter()

            action_data, usage = get_next_action(
                user_query=state.user_query,
                observations=state.observations
            )

            latency = time.perf_counter() - start_time

            # 2. Record LLM metrics
            metrics.record_llm_call(
                usage=usage,
                latency=latency
            )

            console.print(
                f"[dim]LLM latency: {latency:.3f} seconds[/dim]"
            )

            console.print("\n[cyan]Planner Decision:[/cyan]")
            console.print(action_data)

            # 3. Detect repeated actions
            current_action = action_data.get("action")
            current_parameters = action_data.get("parameters", {})

            action_signature = (
                current_action,
                str(sorted(current_parameters.items()))
            )

            if current_action != "finish":

                if action_signature in previous_actions:

                    console.print(
                        "[bold red]Repeated action detected![/bold red]"
                    )

                    break

                previous_actions.append(action_signature)

            # 4. Store execution history
            state.add_history(action_data)

            # 5. Execute selected action
            result = execute_action(action_data)

            console.print("\n[green]Execution Result:[/green]")
            console.print(result)

            # 6. Record successful Python tool execution
            if result["status"] == "success":
                metrics.record_tool_call()

            # 7. Check completion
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

            # 8. Store observation
            observation = {
                "step": state.steps,
                "action": action_data,
                "status": result["status"],
                "reason": action_data.get("reason"),
                "result": result["result"]
        }

            state.add_observation(observation)

        except Exception as error:

            console.print(
                f"\n[bold red]Execution Error: {error}[/bold red]"
            )

            break

    # 9. Stopping conditions
    if not state.finished:

        if state.steps >= MAX_STEPS:

            console.print(
                "[bold red]Maximum step limit reached![/bold red]"
            )

        else:

            console.print(
                "[bold red]Agent stopped before completion.[/bold red]"
            )

    # 10. Display execution summary
    summary = metrics.get_summary()
    result_data = {
        "task": user_query,
        "status": "Success" if state.finished else "Failed",
        "steps": state.steps,
        "llm_calls": summary["llm_calls"],
        "tool_calls": summary["tool_calls"],
        "input_tokens": summary["input_tokens"],
        "output_tokens": summary["output_tokens"],
        "total_tokens": summary["total_tokens"],
        "latency": round(summary["total_latency"], 3),
        "cost": round(summary["total_cost"], 8),
        "final_answer": state.final_answer
    }

    save_result(result_data)

    console.print("\n[bold cyan]EXECUTION SUMMARY[/bold cyan]")

    console.print(f"Execution Status: {'Completed' if state.finished else 'Stopped'}")
    console.print(f"Total Steps: {state.steps}")
    console.print(f"LLM Calls: {summary['llm_calls']}")
    console.print(f"Tool Calls: {summary['tool_calls']}")

    console.print(f"Input Tokens: {summary['input_tokens']}")
    console.print(f"Output Tokens: {summary['output_tokens']}")
    console.print(f"Total Tokens: {summary['total_tokens']}")

    console.print(
        f"Total LLM Latency: {summary['total_latency']:.3f} seconds"
    )

    console.print(
        f"Estimated API Cost: ${summary['total_cost']:.8f}"
    )

    if state.finished:
        console.print(f"Final Answer: {state.final_answer}")

    return state
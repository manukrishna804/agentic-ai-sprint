class TrajectoryEvaluator:

    def evaluate(self, simulation_result):

        conversation = simulation_result["conversation"]

        total_turns = len(conversation)

        empty_responses = 0
        valid_responses = 0

        details = []

        for turn in conversation:

            user_message = turn["user"]
            agent_response = turn["agent"]

            is_valid = (
                isinstance(agent_response, str)
                and len(agent_response.strip()) > 0
            )

            if is_valid:
                valid_responses += 1
                status = "PASS"
            else:
                empty_responses += 1
                status = "FAIL"

            details.append({
                "turn": turn["turn"],
                "user_message": user_message,
                "agent_response": agent_response,
                "status": status
            })

        completion_rate = (
            valid_responses / total_turns * 100
            if total_turns else 0
        )

        return {
            "scenario_id": simulation_result["scenario_id"],
            "total_turns": total_turns,
            "valid_responses": valid_responses,
            "empty_responses": empty_responses,
            "completion_rate": round(completion_rate, 2),
            "details": details
        }
class ReliabilityEvaluator:

    def evaluate(self, results, scenarios):

        scenario_results = {}

        for scenario in scenarios:

            scenario_id = scenario["scenario_id"]

            scenario_runs = [
                result for result in results
                if result["scenario_id"] == scenario_id
            ]

            run_status = []

            for simulation in scenario_runs:

                conversation = simulation["conversation"]

                passed = True

                for evaluation in scenario["evaluations"]:

                    turn = evaluation["turn"]

                    actual = conversation[turn - 1]["agent"].lower()

                    expected = evaluation["expected"]

                    evaluation_type = evaluation["type"]

                    if evaluation_type == "contains":
                        check = any(
                            word.lower() in actual
                            for word in expected
                        )

                    elif evaluation_type == "contains_all":
                        check = all(
                            word.lower() in actual
                            for word in expected
                        )

                    else:
                        check = False

                    if not check:
                        passed = False

                run_status.append(passed)

            scenario_results[scenario_id] = run_status

        total_executions = sum(
            len(status)
            for status in scenario_results.values()
        )

        successful_executions = sum(
            sum(status)
            for status in scenario_results.values()
        )

        pass_at_1 = (
            successful_executions / total_executions * 100
            if total_executions else 0
        )

        pass_at_k = sum(
            any(status)
            for status in scenario_results.values()
        ) / len(scenario_results) * 100

        pass_k = sum(
            all(status)
            for status in scenario_results.values()
        ) / len(scenario_results) * 100

        return {
            "scenario_results": scenario_results,
            "total_executions": total_executions,
            "successful_executions": successful_executions,
            "pass_at_1": round(pass_at_1, 2),
            "pass_at_k": round(pass_at_k, 2),
            "pass_k": round(pass_k, 2)
        }
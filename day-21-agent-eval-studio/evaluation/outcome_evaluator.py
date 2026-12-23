class OutcomeEvaluator:

    def evaluate(self, simulation_result, scenario):

        results = []

        conversation = simulation_result["conversation"]

        for evaluation in scenario["evaluations"]:

            turn = evaluation["turn"]

            actual_response = conversation[turn - 1]["agent"]

            expected = evaluation["expected"]

            evaluation_type = evaluation["type"]

            response = actual_response.lower()

            if evaluation_type == "contains":

                passed = any(
                    word.lower() in response
                    for word in expected
                )

            elif evaluation_type == "contains_all":

                passed = all(
                    word.lower() in response
                    for word in expected
                )

            else:
                passed = False

            results.append({
                "turn": turn,
                "expected": expected,
                "actual": actual_response,
                "status": "PASS" if passed else "FAIL"
            })

        total = len(results)

        passed_count = sum(
            result["status"] == "PASS"
            for result in results
        )

        accuracy = (
            passed_count / total * 100
            if total else 0
        )

        return {
            "scenario_id": scenario["scenario_id"],
            "total_tests": total,
            "passed": passed_count,
            "failed": total - passed_count,
            "accuracy": round(accuracy, 2),
            "details": results
        }
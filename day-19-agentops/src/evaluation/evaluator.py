import json

from src.evaluation.dataset import evaluation_dataset
from src.evaluation.llm_judge import evaluate_answer
from src.observability.llm_tracker import tracked_llm_call


def run_evaluation():

    results = []

    for index, item in enumerate(evaluation_dataset, start=1):

        print(f"\nEvaluating Question {index}...")

        question = item["question"]
        expected = item["expected_answer"]

        # Generate answer using the monitored LLM
        generated = tracked_llm_call(question)

        # Evaluate generated answer
        evaluation = evaluate_answer(
            question,
            expected,
            generated
        )

        result = {
            "question": question,
            "generated_answer": generated,
            "evaluation": evaluation
        }

        results.append(result)

        print("\nEvaluation Result:")
        print(json.dumps(evaluation, indent=4))

    # Save evaluation results
    with open(
        "outputs/evaluation_results.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(results, file, indent=4)

    print("\nEvaluation completed!")
    print("Results saved to outputs/evaluation_results.json")


if __name__ == "__main__":

    run_evaluation()
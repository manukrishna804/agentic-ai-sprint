import sys
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DAY12_SRC = (
    PROJECT_ROOT.parent
    / "day-12-stateful-ai-assistant"
    / "src"
)

sys.path.insert(0, str(DAY12_SRC))

from llm import llm


class LLMJudge:

    def evaluate(self, sample):

        prompt = f"""
You are an independent evaluator assessing an AI agent response.

Evaluate whether the actual response correctly answers the question.

QUESTION:
{sample['question']}

EXPECTED ANSWER:
{sample['expected']}

ACTUAL RESPONSE:
{sample['actual']}

Evaluation rules:
1. PASS if the response conveys the correct information.
2. FAIL if the response is incorrect, contradictory, incomplete,
   irrelevant, or empty.
3. Do not reward keyword matching alone.
4. Consider the meaning and context of the response.

Return ONLY valid JSON in this format:

{{
    "decision": "PASS or FAIL",
    "reason": "Brief explanation"
}}
"""

        response = llm.invoke(prompt)

        content = response.content.strip()

        try:
            result = json.loads(content)

        except json.JSONDecodeError:

            start = content.find("{")
            end = content.rfind("}") + 1

            if start == -1 or end == 0:
                raise ValueError(
                    f"Invalid judge response: {content}"
                )

            result = json.loads(content[start:end])

        decision = result["decision"].upper()

        if decision not in ["PASS", "FAIL"]:
            raise ValueError(
                f"Unexpected judge decision: {decision}"
            )

        return {
            "sample_id": sample["sample_id"],
            "human_label": sample["human_label"],
            "judge_label": decision,
            "reason": result["reason"]
        }
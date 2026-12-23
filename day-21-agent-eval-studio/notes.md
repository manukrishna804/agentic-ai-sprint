# Day 21 – AgentEval Studio

## Objective

Build an evaluation framework to test an existing stateful AI agent instead of focusing only on building another AI application.

## Implementation

1. Integrated the Day-12 Stateful AI Assistant using `TargetAgent`.
2. Created simulated user conversations using predefined test scenarios.
3. Implemented outcome evaluation using expected response checks.
4. Added trajectory evaluation to measure valid responses across conversation turns.
5. Implemented repeated-run reliability testing.
6. Developed an LLM-as-a-Judge module and calibrated it using labelled examples.
7. Added a regression gate with an 80% minimum accuracy threshold.
8. Configured GitHub Actions to automate regression testing.

## Evaluation Metrics

| Metric | Purpose |
|---|---|
| Outcome Accuracy | Measures whether expected answers are produced. |
| Trajectory Completion | Measures valid responses across conversation turns. |
| Pass@1 | Success rate across individual executions. |
| Pass@k | Whether each scenario succeeds at least once. |
| Pass^k | Whether each scenario succeeds in every run. |
| Judge Agreement | Compares LLM verdicts with human labels. |

## Key Learnings

- Evaluating agents is as important as building them.
- A correct final answer does not always mean the entire interaction was reliable.
- Repeated runs help identify inconsistent agent behaviour.
- LLM-as-a-Judge can assess semantic correctness beyond simple keyword matching.
- Regression gates help detect performance drops.
- CI automation makes evaluation repeatable.

## Outcome

Successfully built an agent evaluation pipeline with simulation, multiple evaluation methods, reliability metrics, judge calibration, regression testing, and GitHub Actions integration.

**Project:** AgentEval Studio  
**Challenge:** 30-Day Agentic AI Placement Sprint
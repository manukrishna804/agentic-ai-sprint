
import json
from pathlib import Path

import streamlit as st
import pandas as pd


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="AgentEval Studio",
    page_icon="🧪",
    layout="wide"
)

PROJECT_ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_ROOT / "outputs"
DATASET_DIR = PROJECT_ROOT / "datasets"


# ----------------------------------
# DATA LOADING
# ----------------------------------

def load_json(path):

    if not path.exists():
        return None

    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return None


scenarios = load_json(DATASET_DIR / "test_scenarios.json") or []
simulations = load_json(OUTPUT_DIR / "simulation_results.json") or []
reliability_runs = load_json(OUTPUT_DIR / "reliability_runs.json") or []
judge_results = load_json(OUTPUT_DIR / "judge_results.json") or []


# ----------------------------------
# OUTCOME EVALUATION
# ----------------------------------

def check_answer(actual, expected, evaluation_type):

    actual = actual.lower()

    if evaluation_type == "contains":
        return any(word.lower() in actual for word in expected)

    if evaluation_type == "contains_all":
        return all(word.lower() in actual for word in expected)

    return False


total_tests = 0
passed_tests = 0
scenario_metrics = []

simulation_map = {
    item["scenario_id"]: item
    for item in simulations
}

for scenario in scenarios:

    simulation = simulation_map.get(scenario["scenario_id"])

    if not simulation:
        continue

    conversation = simulation.get("conversation", [])
    scenario_total = 0
    scenario_passed = 0

    for evaluation in scenario.get("evaluations", []):

        turn = evaluation["turn"]

        if turn > len(conversation):
            continue

        actual = conversation[turn - 1].get("agent", "")

        passed = check_answer(
            actual,
            evaluation["expected"],
            evaluation["type"]
        )

        scenario_total += 1
        scenario_passed += int(passed)

    total_tests += scenario_total
    passed_tests += scenario_passed

    scenario_metrics.append({
        "Scenario": scenario["name"],
        "Total Checks": scenario_total,
        "Passed": scenario_passed,
        "Failed": scenario_total - scenario_passed,
        "Accuracy (%)": round(
            scenario_passed / scenario_total * 100, 2
        ) if scenario_total else 0
    })


accuracy = (
    passed_tests / total_tests * 100
    if total_tests else 0
)


# ----------------------------------
# TRAJECTORY EVALUATION
# ----------------------------------

total_turns = 0
valid_turns = 0

for simulation in simulations:

    for turn in simulation.get("conversation", []):

        total_turns += 1

        if turn.get("agent", "").strip():
            valid_turns += 1


trajectory_rate = (
    valid_turns / total_turns * 100
    if total_turns else 0
)


# ----------------------------------
# RELIABILITY METRICS
# ----------------------------------

reliability_metrics = {}

for scenario in scenarios:

    scenario_id = scenario["scenario_id"]

    runs = [
        item for item in reliability_runs
        if item["scenario_id"] == scenario_id
    ]

    statuses = []

    for run in runs:

        conversation = run.get("conversation", [])
        passed = True

        for evaluation in scenario.get("evaluations", []):

            turn = evaluation["turn"]

            if turn > len(conversation):
                passed = False
                continue

            actual = conversation[turn - 1].get("agent", "")

            if not check_answer(
                actual,
                evaluation["expected"],
                evaluation["type"]
            ):
                passed = False

        statuses.append(passed)

    if statuses:
        reliability_metrics[scenario_id] = statuses


all_statuses = [
    status
    for statuses in reliability_metrics.values()
    for status in statuses
]

pass_at_1 = (
    sum(all_statuses) / len(all_statuses) * 100
    if all_statuses else 0
)

pass_at_k = (
    sum(any(statuses) for statuses in reliability_metrics.values())
    / len(reliability_metrics) * 100
    if reliability_metrics else 0
)

pass_k = (
    sum(all(statuses) for statuses in reliability_metrics.values())
    / len(reliability_metrics) * 100
    if reliability_metrics else 0
)


# ----------------------------------
# JUDGE CALIBRATION
# ----------------------------------

judge_agreement = 0

if judge_results:

    agreements = sum(
        item["human_label"] == item["judge_label"]
        for item in judge_results
    )

    judge_agreement = agreements / len(judge_results) * 100


# ----------------------------------
# REGRESSION GATE
# ----------------------------------

REGRESSION_THRESHOLD = 80

regression_status = (
    "PASS" if accuracy >= REGRESSION_THRESHOLD else "FAIL"
)


# ----------------------------------
# DASHBOARD UI
# ----------------------------------

st.title("🧪 AgentEval Studio")

st.markdown(
    "### Advanced Evaluation & Reliability Testing Platform"
)

st.caption(
    "Evaluate agent behaviour, measure reliability "
    "and detect performance regressions."
)

st.divider()


# Overview metrics

st.subheader("📊 Evaluation Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Evaluation Checks",
    total_tests
)

col2.metric(
    "Agent Accuracy",
    f"{accuracy:.2f}%"
)

col3.metric(
    "Pass^k Reliability",
    f"{pass_k:.2f}%"
)

col4.metric(
    "Judge Agreement",
    f"{judge_agreement:.2f}%"
)

st.divider()


# Detailed metrics

st.subheader("📈 Performance Metrics")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Trajectory Completion",
    f"{trajectory_rate:.2f}%",
    f"{valid_turns}/{total_turns} valid turns"
)

col2.metric(
    "Pass@1",
    f"{pass_at_1:.2f}%"
)

col3.metric(
    "Pass@k",
    f"{pass_at_k:.2f}%"
)

st.divider()


# Regression status

st.subheader("🚦 Regression Gate")

if regression_status == "PASS":

    st.success(
        f"PASS — Agent accuracy is {accuracy:.2f}%. "
        f"Required threshold: {REGRESSION_THRESHOLD}%."
    )

else:

    st.error(
        f"FAIL — Agent accuracy is {accuracy:.2f}%. "
        f"Required threshold: {REGRESSION_THRESHOLD}%."
    )


st.divider()


# Scenario breakdown

st.subheader("🎯 Scenario-wise Evaluation")

if scenario_metrics:

    df = pd.DataFrame(scenario_metrics)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.bar_chart(
        df.set_index("Scenario")["Accuracy (%)"]
    )

else:

    st.info("No outcome evaluation data available.")


st.divider()


# Evaluation modules

st.subheader("⚙️ Evaluation Modules")

col1, col2 = st.columns(2)

with col1:

    st.info(
        "**Outcome Evaluation**\n\n"
        "Measure whether the agent produces correct results."
    )

    st.info(
        "**Trajectory Evaluation**\n\n"
        "Inspect conversation completion and response validity."
    )

    st.info(
        "**Reliability Testing**\n\n"
        "Measure consistency across repeated executions."
    )

with col2:

    st.info(
        "**Simulated User**\n\n"
        "Test agent behaviour across multi-turn conversations."
    )

    st.info(
        "**LLM Judge Calibration**\n\n"
        "Compare AI evaluation with human assessments."
    )

    st.info(
        "**Regression Testing**\n\n"
        "Detect performance degradation automatically."
    )


# Data availability

st.divider()

st.subheader("📁 Data Sources")

data_files = {
    "Test Scenarios": DATASET_DIR / "test_scenarios.json",
    "Simulation Results": OUTPUT_DIR / "simulation_results.json",
    "Reliability Runs": OUTPUT_DIR / "reliability_runs.json",
    "Judge Results": OUTPUT_DIR / "judge_results.json"
}

for name, path in data_files.items():

    if path.exists():
        st.success(f"{name}: Available")

    else:
        st.warning(f"{name}: Not available")


st.caption(
    "AgentEval Studio | Day 21 — 30-Day Agentic AI Sprint"
)

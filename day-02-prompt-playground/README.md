# Day 2 – Prompt Playground

## Overview

A Prompt Playground built using Python and the Groq API to compare different prompting techniques and evaluate their performance.

## Prompting Techniques

1. Zero-shot prompting
2. Few-shot prompting
3. Role prompting
4. Reasoning-oriented prompting

## Tech Stack

- Python
- Groq API
- GPT-OSS-20B
- CSV
- Python-dotenv

## Project Structure

```text
day-02-prompt-playground/
├── src/
│   ├── main.py
│   ├── prompts.py
│   ├── metrics.py
│   └── evaluator.py
├── data/
│   └── test_prompts.json
├── outputs/
├── results.csv
├── evaluations.csv
├── comparison.csv
├── requirements.txt
├── .env.example
└── README.md
```

## Evaluation Methodology

Three test questions were evaluated using four prompting techniques, producing 12 LLM responses.

The following metrics were recorded:

- Input tokens
- Output tokens
- Total tokens
- API latency
- Estimated API cost
- Quality score (1–5)

## Results

| Technique | Average Quality | Total Tokens | Average Latency | Total Cost |
|---|---:|---:|---:|---:|
| Zero-shot | 4.67 | 2740 | 1.2774 s | $0.00093605 |
| Few-shot | 4.00 | 2151 | 0.9694 s | $0.00067556 |
| Role | 4.67 | 2544 | 1.1069 s | $0.00083129 |
| Reasoning | 4.67 | 2377 | 2.8991 s | $0.00077915 |

## Key Findings

- Few-shot prompting had the lowest token usage and estimated cost.
- Role prompting achieved a strong balance between quality, cost and latency.
- Reasoning-oriented prompting achieved high quality but had the highest average latency.
- Prompting technique performance depends on the task.

## Conclusion

This project demonstrates how different prompting techniques influence LLM response quality, token consumption, latency and estimated API cost.

The results are preliminary because the benchmark uses only three questions.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your Groq API key in `.env`.

Run the playground:

```bash
python -m src.main
```

Run the evaluator:

```bash
python -m src.evaluator
```
# Day 3 – Structured Candidate Information Extractor

A Python-based AI application that converts unstructured candidate information into structured JSON using the Groq API and validates the generated output using Pydantic.

This project is part of my **30-Day Agentic AI Placement Sprint**.

## 1. Problem Statement

Candidate information is often available in unstructured formats such as resumes, messages and personal descriptions.

Extracting specific information manually can be time-consuming.

This project uses a Large Language Model (LLM) to extract candidate details from unstructured text and convert them into structured JSON.

The generated output is validated using Pydantic before being accepted by the application.

## 2. Features

- Extract candidate information from unstructured text.
- Generate structured JSON using the Groq API.
- Validate extracted information using Pydantic.
- Handle missing optional information using `null`.
- Validate field types and constraints.
- Retry when JSON parsing or validation fails.
- Handle selected Groq API errors.
- Implement exponential backoff for API retries.
- Basic prompt-injection awareness.
- Track prompt tokens and completion tokens.
- Measure execution latency.
- Calculate estimated API usage cost.
- Evaluate extraction accuracy using sample documents.
- Log real-time user prompts and model responses into CSV.

## 3. Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Groq API | LLM-powered information extraction |
| GPT-OSS-20B | Language model |
| Pydantic | Data validation |
| JSON Schema | Structured output definition |
| JSON | Data exchange format |
| CSV | Evaluation and application logging |
| python-dotenv | Environment variable management |

## 4. Project Structure

```text
day-03-structured-extractor/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── extractor.py
│   ├── schemas.py
│   ├── validator.py
│   └── evaluator.py
│
├── tests/
│   ├── __init__.py
│   ├── test_extractor.py
│   ├── test_validation.py
│   └── test_retry.py
│
├── data/
│   └── sample_inputs.json
│
├── outputs/
│
├── app_runs.csv
├── results.csv
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── notes.md
```

## 5. Extracted Information

The application extracts six candidate attributes.

| Field | Data Type | Description |
|---|---|---|
| name | String | Candidate's full name |
| age | Integer / Null | Candidate's age |
| degree | String / Null | Educational qualification |
| college | String / Null | College or institution |
| skills | List of strings | Candidate's skills |
| job_role | String / Null | Preferred job role |

### Example Input

```text
My name is Arun Kumar.
I am 22 years old.
I completed B.Tech in Computer Science.
I studied at ABC Engineering College.
My skills include Python, SQL and Java.
I am interested in Backend Developer positions.
```

### Example Output

```json
{
    "name": "Arun Kumar",
    "age": 22,
    "degree": "B.Tech in Computer Science",
    "college": "ABC Engineering College",
    "skills": [
        "Python",
        "SQL",
        "Java"
    ],
    "job_role": "Backend Developer"
}
```

## 6. Application Architecture

```text
             User Input
                 |
                 v
              main.py
                 |
                 v
            extractor.py
                 |
                 v
              Groq API
                 |
                 v
          Structured JSON
                 |
                 v
           JSON Parsing
                 |
                 v
         Pydantic Validation
                 |
           +-----+------+
           |            |
         Valid        Invalid
           |            |
           v            v
       Return JSON   Retry Request
           |            |
           v            |
       Display Result <-+
           |
           v
      Execution Metrics
           |
           v
       app_runs.csv
```

### Application Workflow

1. The user enters multiline candidate information.
2. `main.py` collects the input.
3. The input is passed to `extractor.py`.
4. The extractor sends the information to the Groq API.
5. The model generates structured JSON.
6. Python parses the JSON response.
7. Pydantic validates the generated information.
8. If validation fails, the extractor retries.
9. If validation succeeds, the application displays the extracted information.
10. Execution metrics are displayed.
11. The actual input, generated JSON and execution metrics are saved in `app_runs.csv`.

## 7. Pydantic Validation

Pydantic is used to validate the generated JSON against a predefined `Candidate` model.

The schema checks:

- Required fields.
- Expected data types.
- Optional fields.
- Age constraints.
- Unexpected additional fields.

For example, an age of `150` is rejected because the schema requires an age below 100.

## 8. Retry Mechanism and Exponential Backoff

The application supports up to three extraction attempts.

### Validation Retry

If JSON parsing or Pydantic validation fails:

1. The validation error is captured.
2. The previous model response is added to the conversation.
3. The model is asked to correct the response.
4. The corrected response is validated again.

### API Error Retry

Selected API errors, including connection errors, rate limits and internal server errors, are handled separately.

Exponential backoff is used to increase the waiting time between API retries.

```python
retry_delay = INITIAL_RETRY_DELAY * (2 ** (attempt - 1))
```

With an initial delay of one second:

- First retry: 1 second.
- Second retry: 2 seconds.

## 9. Real-Time Application Logging

One of the important features of this project is real-time logging.

Whenever the user runs `main.py` and submits candidate information, the application automatically saves the interaction into `app_runs.csv`.

### Logged Information

| Column | Description |
|---|---|
| timestamp | Date and time of extraction |
| input_prompt | Original user input |
| output_json | JSON generated by Groq |
| attempts | Total extraction attempts |
| retries | Number of retries |
| prompt_tokens | Input tokens |
| completion_tokens | Output tokens |
| total_tokens | Total tokens |
| latency_seconds | Execution time |
| status | Success or failure |
| error | Error information, if any |

### Example

Input:

```text
My name is Manu Krishna.
I am 22 years old.
I am a B.Tech Information Technology student.
My skills include Python, SQL and FastAPI.
I am interested in AI Engineer positions.
```

Generated JSON:

```json
{
    "name": "Manu Krishna",
    "age": 22,
    "degree": "B.Tech Information Technology",
    "college": null,
    "skills": [
        "Python",
        "SQL",
        "FastAPI"
    ],
    "job_role": "AI Engineer"
}
```

The application appends each new interaction to `app_runs.csv`, preserving previous records.

## 10. Evaluation

The project includes a separate evaluator that processes sample candidate documents from:

```text
data/sample_inputs.json
```

It compares the extracted information against predefined expected values.

### Evaluation Metrics

- Valid JSON rate.
- Field accuracy.
- Number of retries.
- Prompt tokens.
- Completion tokens.
- Total tokens.
- Estimated cost per document.

### Initial Evaluation Results

The initial evaluation was performed using three sample documents.

| Metric | Result |
|---|---:|
| Total samples | 3 |
| Successful extractions | 3 |
| Valid JSON rate | 100% |
| Field accuracy | 100% |
| Retries | 0 |
| Prompt tokens | 1,638 |
| Completion tokens | 522 |
| Total tokens | 2,160 |
| Estimated total cost | $0.00016038 |
| Average estimated cost/document | $0.00005346 |

These results represent an initial three-sample evaluation, not a large-scale benchmark.

The cost is an estimate based on the pricing assumptions configured in the evaluator.

## 11. Difference Between CSV Files

The project maintains two separate CSV files.

### results.csv

Stores benchmark evaluation results from `evaluator.py`.

It includes:
- Sample ID.
- Expected field accuracy.
- Retry count.
- Token usage.
- Latency.
- Estimated cost.
- Evaluation status.

### app_runs.csv

Stores actual application interactions from `main.py`.

It includes:
- Timestamp.
- Original user prompt.
- Groq-generated JSON.
- Attempts and retries.
- Token usage.
- Execution latency.
- Application status.
- Error information.

This separation keeps benchmark evaluation independent from real-time application usage.

## 12. Running the Project

### Prerequisites

- Python 3.10 or above.
- Groq API key.

### Step 1: Clone the repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to the project

```bash
cd agentic-ai-sprint/day-03-structured-extractor
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your actual API key.

### Step 5: Run the interactive application

```bash
python -m src.main
```

Enter candidate information and type `END` on a separate line when finished.

Successful and failed application interactions are logged in `app_runs.csv`.

### Step 6: Run tests

```bash
python -m tests.test_extractor
python -m tests.test_validation
python -m tests.test_retry
```

### Step 7: Run benchmark evaluation

```bash
python -m src.evaluator
```

The benchmark results are saved in `results.csv`.

## 13. Key Concepts Learned

- Structured LLM outputs.
- JSON Schema.
- Pydantic models and validation.
- Missing information handling.
- Error handling.
- Validation retries.
- Exponential backoff.
- Prompt-injection awareness.
- Token usage tracking.
- Execution latency measurement.
- Cost estimation.
- Basic LLM evaluation.
- Real-time application logging.

## 14. Future Improvements

- Support direct resume PDF uploads.
- Extract additional candidate information.
- Improve evaluation using a larger dataset.
- Add more comprehensive prompt-injection defenses.
- Support multiple LLM providers.
- Build a web-based interface.
- Add more robust API error handling.
- Export application logs into a database.

## 15. Day 3 Self-Check

**Question: Why can't you trust raw model JSON?**

Raw model JSON cannot be trusted directly because an LLM may generate malformed JSON, incorrect data types, missing fields, unexpected fields or invalid values.

Even if the response is syntactically valid JSON, it may not follow the application's expected schema.

Pydantic validates the generated data against a predefined model before the application accepts it.

However, schema validation does not guarantee factual correctness. Extracted information must also be compared against reliable source information when accuracy matters.

---

**Day 3 Status: Core Implementation Completed.**

Part of the 30-Day Agentic AI Placement Sprint.
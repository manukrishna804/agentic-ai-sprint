# Day 3 – Structured Candidate Information Extractor

A Python-based AI application that extracts structured candidate information from unstructured text using the Groq API and validates the generated output using Pydantic.

This project is part of my **30-Day Agentic AI Placement Sprint**.

## 1. Problem Statement

Candidate information is often available in unstructured formats, such as resumes, messages, and personal descriptions.

Extracting specific information manually can be time-consuming.

This project solves that problem by using an LLM to convert unstructured candidate information into structured JSON.

The extracted information is validated using Pydantic to ensure that the output follows the expected schema.

## 2. Features

- Extract candidate information from unstructured text.
- Generate structured JSON using the Groq API.
- Validate extracted data using Pydantic.
- Handle missing optional information using `null`.
- Reject invalid field values through schema validation.
- Retry extraction when JSON parsing or validation fails.
- Handle selected Groq API errors.
- Implement exponential backoff for API retries.
- Track prompt tokens, completion tokens, total tokens, and execution latency.
- Include basic prompt-injection awareness.

## 3. Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Groq API | LLM-powered information extraction |
| GPT-OSS-20B | Language model |
| Pydantic | Data validation |
| JSON | Structured output format |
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
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
├── notes.md
└── results.csv
```

## 5. Extracted Information

The application extracts the following fields:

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
   Return JSON    Retry Request
        |            |
        v            |
   Display Result <-+
        |
        v
   Execution Metrics
```

### Workflow

1. The user enters candidate information through the command-line interface.
2. `main.py` collects the multiline input.
3. The input is passed to `extractor.py`.
4. The extractor sends the input to the Groq API with extraction instructions and a JSON schema.
5. The model generates structured JSON.
6. Python parses the JSON response.
7. Pydantic validates the extracted information.
8. If validation fails, the application retries the extraction.
9. If validation succeeds, the application returns the candidate information.
10. Execution metrics are displayed.

## 7. Validation and Retry Mechanism

Pydantic is used to validate the generated JSON against the `Candidate` schema.

The schema checks:
- Required fields.
- Expected data types.
- Optional values.
- Age constraints.
- Unexpected extra fields.

For example, an age of `150` is rejected because the schema restricts age to a value below 100.

### Retry Mechanism

The application supports up to three extraction attempts.

If JSON parsing or Pydantic validation fails, the previous response and validation error are provided to the model so it can attempt a correction.

Selected API errors, including connection errors, rate limits, and internal server errors, are also retried.

Exponential backoff is used for these API errors:

```python
retry_delay = INITIAL_RETRY_DELAY * (2 ** (attempt - 1))
```

With an initial delay of one second, the retry delays are:

- First retry: 1 second
- Second retry: 2 seconds

## 8. Running the Project

### Prerequisites

- Python 3.10 or above.
- A Groq API key.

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

### Step 5: Run the application

From the repository root:

```bash
python -m src.main
```

Enter candidate information and type `END` on a separate line to finish the input.

### Step 6: Run tests

```bash
python -m tests.test_extractor
python -m tests.test_validation
python -m tests.test_retry
```

### Step 7: Run the evaluation

```bash
python -m src.evaluator
```

The evaluation results are saved in `results.csv`.

## 9. Evaluation Results

The application was evaluated using three sample candidate documents.

| Metric | Result |
|---|---:|
| Total samples | 3 |
| Successful extractions | 3 |
| Valid JSON rate | 100% |
| Field accuracy | 100% |
| Retries during evaluation | 0 |
| Prompt tokens | 1,638 |
| Completion tokens | 522 |
| Total tokens | 2,160 |
| Total estimated cost | $0.00016038 |
| Average estimated cost/document | $0.00005346 |

**Note:** These are initial evaluation results based on three samples. The cost is an estimate using the pricing assumptions configured in the evaluator, not a verified billing amount.

## 10. Testing

The following tests were performed:

| Test | Expected Behaviour | Status |
|---|---|---|
| Basic extraction | Extract candidate details | Passed |
| Missing fields | Return null or empty list | Passed |
| Invalid age | Reject age 150 | Passed |
| Validation retry | Correct invalid output on retry | Passed |
| Prompt-injection test | Do not follow conflicting instructions embedded in input | Passed |
| Evaluation | Process three sample documents | Passed |

The prompt-injection test is a basic demonstration, not a guarantee against all prompt-injection attacks.

## 11. Key Concepts Learned

- Structured LLM outputs.
- JSON Schema.
- Pydantic models and validation.
- Handling missing information.
- Error handling and retry mechanisms.
- Exponential backoff.
- Prompt-injection awareness.
- Token usage tracking.
- Execution latency measurement.
- Basic LLM evaluation.

## 12. Day 3 Self-Check

**Question: Why can't you trust raw model JSON?**

Raw model JSON cannot be trusted without validation because an LLM may generate:

1. Incorrect data types.
2. Missing required fields.
3. Unexpected extra fields.
4. Invalid field values.
5. Malformed JSON that cannot be parsed.

Pydantic helps address these problems by validating the generated data against a predefined schema.

It checks the structure, types, and constraints before the application accepts the output.

However, schema validation does not guarantee that the extracted information is factually correct. That requires comparison with reliable source data or ground-truth evaluation.

## 13. Future Improvements

- Support direct resume PDF uploads.
- Extract additional candidate information.
- Improve evaluation using a larger dataset.
- Add more comprehensive prompt-injection defenses.
- Support multiple LLM providers.
- Build a web-based interface.
- Add more robust API error handling.

---

**Day 3 Status: Core Implementation Completed**

Part of the 30-Day Agentic AI Placement Sprint.
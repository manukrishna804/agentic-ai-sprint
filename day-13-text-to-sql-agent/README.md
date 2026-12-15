# Day 13 -- Text-to-SQL AI Data Analyst

An AI-powered data analyst that converts natural-language questions into
SQL, validates the generated query, executes it against a read-only
SQLite database, and presents the results with interactive
visualizations and AI-generated business insights.

## Project overview

**Challenge:** Day 13 of the 30-Day Agentic AI Placement Sprint\
**Build:** Text-to-SQL data analyst agent\
**Core question:** Can a user explore structured data by asking
questions in plain English instead of writing SQL?

The application uses a Groq-hosted language model to generate SQL from a
user's question and the available database schema. SQLGlot checks the
generated statement before it is passed to a read-only SQLite
connection. Streamlit provides the interface, while Plotly displays
charts.

## Features

-   **Natural-language-to-SQL:** Ask questions about the `employees`
    table in plain English.
-   **Schema grounding:** The SQL-generation prompt receives
    database/table schema context.
-   **SQL validation:** SQLGlot parses the generated SQL and permits a
    single `SELECT` statement; write/DDL statements and multiple
    statements are rejected.
-   **Read-only execution:** Queries run through a SQLite connection
    opened in read-only mode.
-   **Results display:** Query results are presented in a table, with
    CSV export.
-   **Interactive charts:** Supports chart types such as bar, line, pie,
    scatter and histogram, where the result columns are suitable.
-   **AI-generated insights:** A Groq model summarizes returned data and
    suggests a useful next question.
-   **Conversation history:** Successful questions, SQL and results are
    kept in Streamlit session state.
-   **Context-aware follow-ups:** Recent conversation turns are supplied
    to SQL generation so follow-up questions can use earlier context.
-   **Database explorer:** Inspect tables and schemas, and create tables
    or insert records through the app.

## Architecture

``` text
User question
     |
     v
Streamlit dashboard
     |
     v
Conversation history + database schema
     |
     v
Groq LLM – SQL generation
     |
     v
SQLGlot validator
     |
     +---- Invalid SQL ----> Show validation error
     |
     v
Read-only SQLite connection
     |
     v
Query execution
     |
     +----> Results table / CSV
     |
     +----> Plotly visualization
     |
     +----> Groq business insights
     |
     v
Conversation history
```

## Technology stack

  Component                    Technology
  ---------------------------- -----------------------------------------
  Language                     Python
  User interface               Streamlit
  LLM API                      Groq API
  SQL generation               LLM prompt with database schema context
  SQL parsing and validation   SQLGlot
  Database                     SQLite
  Read-only query execution    SQLite URI `mode=ro`
  Data handling                Pandas
  Visualization                Plotly
  Configuration                python-dotenv

## Project structure

``` text
day-13-text-to-sql-agent/
├── app/
│   ├── __init__.py
│   ├── database/
│   │   ├── __init__.py
│   │   ├── connection.py
│   │   └── manager.py
│   ├── agent/
│   │   ├── sql_generator.py
│   │   ├── sql_validator.py
│   │   ├── query_executor.py
│   │   ├── insight_generator.py
│   │   └── conversation.py
│   └── ui/
│       └── dashboard.py
├── data/
│   └── analyst.db
├── outputs/
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── notes.md
```

## Setup and run

### 1. Clone the repository

``` bash
git clone <your-repository-url>
cd day-13-text-to-sql-agent
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

``` bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure the Groq API key

Create a `.env` file in the project root:

``` env
GROQ_API_KEY=your_groq_api_key
# Optional: override the model configured in the source
GROQ_MODEL=llama-3.3-70b-versatile
```

Keep `.env` out of version control. Never commit API keys.

### 5. Run the application

Run this command from the project root (the directory containing
`app/`):

``` bash
python -m streamlit run app/ui/dashboard.py
```

Streamlit will print the local address to open in your browser.

## Example questions

The sample database contains an `employees` table with employee ID,
name, department, salary and experience fields.

1.  Show the top 5 highest-paid employees.
2.  How many employees are working in each department?
3.  Compare the average salary across departments.
4.  Show employees earning more than 50000.
5.  Which department has the highest average salary?
6.  What is the average salary in HR?
7.  What is the average salary in IT?
8.  Find employees with more than 5 years of experience.
9.  Show the total salary expenditure by department.
10. Who is the highest-paid employee?

For a follow-up demonstration, ask: **"How many employees are working in
each department?"**, then **"What about HR?"**, then **"And IT?"**.
Check that the generated SQL matches the intended context.

## Safety and current limitations

-   The validator is designed to allow one `SELECT` statement and reject
    common write/DDL operations and multiple statements.
-   The executor uses a read-only SQLite connection as an additional
    safeguard.
-   These controls are a useful baseline, not a complete security
    boundary for an internet-facing production system. Further hardening
    should include strict table/column allow-lists, query timeouts and
    resource limits, function restrictions, robust error handling, and
    adversarial testing.
-   The LLM can still generate incorrect SQL. Always inspect the
    generated SQL and validate results against known answers.
-   Conversation history is stored in Streamlit session state; it is not
    persistent across application restarts.
-   AI-generated insights depend on the model and the returned query
    data. They should be treated as suggestions, not authoritative
    conclusions.
-   The sample project is intended for a controlled demo, not
    unrestricted access to sensitive databases.

## Evaluation and results

The sprint asks each daily build to report measurable results. Do not
report estimates as measured results. Run a fixed evaluation set (the
Day 13 target is 20 questions), record actual outcomes, and update this
table.

  ------------------------------------------------------------------------
  Metric                                      Result How to measure
  --------------------- ---------------------------- ---------------------
  Execution accuracy                Not measured yet Correctly executed
                                                     queries / total test
                                                     questions

  SQL validation tests            Basic tests passed Record accepted and
                                                     rejected test cases

  Read-only safety               Basic checks passed Verify write/DDL and
                                                     multi-statement
                                                     queries are rejected
                                                     and the database
                                                     remains unchanged

  Average latency                   Not measured yet Time each question
                                                     from submission to
                                                     displayed result

  Tokens per question           Not instrumented yet Capture provider
                                                     usage metadata, when
                                                     available

  Cost per question                 Not measured yet Calculate from actual
                                                     token usage and
                                                     current provider
                                                     pricing

  Retry count                       Not measured yet Count
                                                     regeneration/retry
                                                     attempts per question
  ------------------------------------------------------------------------

Suggested evaluation set: 20 representative questions covering filters,
sorting, aggregation, grouping, joins if added later, and contextual
follow-ups. Keep the questions and expected answers in a repeatable test
file.

## Future improvements

-   Build a repeatable 20-question evaluation suite with expected
    SQL/results.
-   Log latency, token usage, estimated cost and retry count for each
    request.
-   Add stronger SQL policy checks, table/column allow-lists and
    execution timeouts.
-   Add automated tests for schema grounding, follow-up questions and
    malicious prompts.
-   Persist conversation sessions when required.
-   Add authentication and role-based access before connecting real or
    sensitive databases.

## Learning outcomes

-   Text-to-SQL prompting and schema grounding.
-   LLM integration with an application workflow.
-   SQL parsing, validation and read-only database access.
-   Separating generation, validation, execution and presentation into
    modules.
-   Context-aware follow-up questions and session-based conversation
    state.
-   Presenting query results through charts and generated explanations.
-   Understanding why accuracy, latency, cost and safety must be
    measured.

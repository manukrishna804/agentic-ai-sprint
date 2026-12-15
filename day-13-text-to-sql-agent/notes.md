# Day 13 -- Learning Notes

## Topic: Text-to-SQL and schema grounding

### 1. What is Text-to-SQL?

Text-to-SQL is a technique in which a system converts a question written
in natural language into a SQL query.

Example:

**User question:** "Show the top 5 highest-paid employees."

**Generated SQL:**

``` sql
SELECT name, department, salary
FROM employees
ORDER BY salary DESC
LIMIT 5;
```

The user asks a question in ordinary language; the application generates
and executes a database query.

### 2. What is schema grounding?

Schema grounding means giving the language model information about the
actual database structure before asking it to generate SQL.

For this project, the model needs to know:

-   Table name: `employees`
-   Columns: `employee_id`, `name`, `department`, `salary`, `experience`
-   Column data types and, where useful, relationships or constraints

Without schema context, the model may invent table names or columns that
do not exist. Providing the schema helps the model generate queries that
match the database.

### 3. Application workflow

1.  The user enters a natural-language question.
2.  The application obtains the database schema.
3.  The SQL generator sends the question and schema context to the Groq
    LLM.
4.  The LLM returns a SQL statement.
5.  SQLGlot parses and validates the statement.
6.  The validator permits only one `SELECT` statement and rejects
    write/DDL operations and multiple statements.
7.  The query executor opens the SQLite database in read-only mode and
    runs the query.
8.  The UI displays the result as a table and, when suitable, a Plotly
    chart.
9.  The insight generator can summarize the returned data.
10. The conversation module stores the question, SQL and results in the
    current Streamlit session so later questions can use recent context.

### 4. Why must a SQL agent be read-only?

A natural-language interface gives an LLM influence over database
queries. If unrestricted SQL is executed, a generated query could modify
or delete data.

A read-only design reduces this risk:

-   The validator rejects non-`SELECT` statements.
-   The executor connects to SQLite using read-only mode.
-   The application displays the generated SQL so it can be inspected.

Read-only access is an important baseline, but it does not make the
application completely secure. Production systems also need table/column
permissions, query limits, timeouts, auditing and adversarial testing.

### 5. Why use SQLGlot?

SQLGlot is a SQL parser and transpiler. In this project, it is used to
parse SQL using the SQLite dialect and inspect the statement type before
execution.

The validation logic checks that:

-   SQL can be parsed.
-   Exactly one statement is present.
-   The statement is a `SELECT`.
-   Common write and DDL operations are rejected.

A parser-based check is more reliable than simply searching the query
text for words such as `DELETE` or `DROP`.

### 6. Why use a read-only SQLite connection?

The query executor opens SQLite with a URI containing `mode=ro`. This
asks SQLite to open the database in read-only mode. It provides a second
safeguard beyond the SQL validator.

The validator and read-only connection serve different purposes: -
Validator: checks whether the SQL statement is allowed by the
application's policy. - Read-only connection: prevents database writes
through that connection.

### 7. Context-aware follow-up questions

A follow-up question may depend on an earlier question.

Example conversation:

1.  "How many employees are working in each department?"
2.  "What about HR?"
3.  "And IT?"

The SQL generator receives recent conversation history along with the
latest question. This gives the model context to interpret short
follow-ups.

This is basic context-aware generation. It does not guarantee that every
ambiguous follow-up will be interpreted correctly, so generated SQL and
results should be checked.

### 8. AI-generated business insights

After SQL execution, the application can send the question and returned
data to an LLM to produce: - Key findings - Observations - A suggested
next question

The insight prompt should instruct the model not to invent values or
conclusions that are not supported by the query results. The generated
explanation is still model output and should be verified.

### 9. Main modules

  -----------------------------------------------------------------------
  File                                Responsibility
  ----------------------------------- -----------------------------------
  `database/connection.py`            Creates database connections,
                                      including read-only access

  `database/manager.py`               Lists tables, reads schemas/data
                                      and supports database management
                                      actions

  `agent/sql_generator.py`            Generates SQL from the question,
                                      schema and recent conversation

  `agent/sql_validator.py`            Parses SQL and enforces the allowed
                                      statement policy

  `agent/query_executor.py`           Executes validated SQL against
                                      SQLite

  `agent/insight_generator.py`        Generates business insights from
                                      query results

  `agent/conversation.py`             Stores and retrieves session
                                      conversation history

  `ui/dashboard.py`                   Streamlit dashboard and user
                                      interaction
  -----------------------------------------------------------------------

### 10. Technologies used

-   **Python:** application logic.
-   **Groq API:** language-model inference for SQL generation and
    insights.
-   **SQLite:** sample relational database.
-   **SQLGlot:** SQL parsing and validation.
-   **Streamlit:** interactive web interface.
-   **Pandas:** tabular result handling.
-   **Plotly:** interactive visualizations.
-   **python-dotenv:** environment-variable configuration.

## Testing notes

The implementation was tested with example questions such as: - Top 5
highest-paid employees. - Employee count in IT. - Average salary. -
Employees with more than 5 years of experience. - Department with the
highest average salary.

Basic validator tests were also run: - A `SELECT` statement was
accepted. - `DELETE`, `DROP` and `UPDATE` statements were rejected. -
Multiple SQL statements were rejected.

The generated queries were executed against the sample employees
database and returned expected results for the tested questions.

**Important:** This is not a completed 20-question benchmark. Accuracy
percentage, average latency, token usage and cost have not yet been
measured systematically. Record those values from repeatable tests
before publishing them as results.

## Interview preparation

### Q1. Explain your Day 13 project.

I built a Text-to-SQL AI Data Analyst that allows users to ask questions
about a SQLite database in natural language. A Groq LLM generates SQL
using the database schema as context. Before execution, SQLGlot
validates the query and allows only a single `SELECT` statement. The
query then runs through a read-only SQLite connection. The Streamlit
dashboard displays the results, creates interactive Plotly charts, and
can generate business insights. I also added session-based conversation
history so that follow-up questions can use previous context.

### Q2. What is the main challenge in Text-to-SQL?

The main challenge is generating SQL that is syntactically valid and
semantically correct for the actual database schema. A query can be
valid SQL but still answer the wrong question. Schema grounding,
validation and testing against expected results help address this.

### Q3. Why not execute the LLM output directly?

LLM output is not trusted input. It may contain invalid SQL, unintended
operations or multiple statements. The application parses and validates
the SQL first, then uses a read-only database connection as an
additional safeguard.

### Q4. Is SQL validation alone enough for production?

No. The current implementation is a learning/demo baseline. A production
system should also enforce table and column permissions, query timeouts,
resource limits, function restrictions, authentication, logging and
adversarial security tests.

### Q5. What is the difference between SQL validation and read-only execution?

SQL validation checks whether a query follows the application's SQL
policy. Read-only execution restricts the database connection from
modifying data. They are separate layers of protection.

### Q6. How does conversation memory help?

It stores recent questions, generated SQL and results in the Streamlit
session. The SQL generator can use this context to understand follow-up
questions such as "What about HR?" after a department-wise query.

### Q7. What would you improve next?

I would create a repeatable 20-question evaluation set, measure
execution accuracy, latency, retries and token cost, strengthen SQL
restrictions, add timeouts and table-level permissions, and test
ambiguous follow-ups and prompt-injection attempts.

## Day 13 self-check

**Question from the sprint:** Why must a SQL agent be read-only?

**Answer:** Because SQL is capable of changing or deleting database
records. Since SQL is generated by an LLM, its output must be treated as
untrusted. A read-only connection reduces the possibility of data
modification, while SQL validation blocks disallowed statements before
execution. Both controls should be combined with additional safeguards
for production use.

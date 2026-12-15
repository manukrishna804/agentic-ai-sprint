import sqlglot
from sqlglot import exp


def validate_sql(sql_query):
    """
    Validate generated SQL before execution.
    Only single SELECT queries are allowed.
    """

    try:
        statements = sqlglot.parse(sql_query, read="sqlite")

        # Reject empty or multiple statements
        if len(statements) != 1 or statements[0] is None:
            return False, "Only one SQL statement is allowed."

        parsed_query = statements[0]

        # Allow only SELECT statements
        if not isinstance(parsed_query, exp.Select):
            return False, "Only SELECT queries are permitted."

        # Reject modifying or dangerous operations
        forbidden = (
            exp.Insert,
            exp.Update,
            exp.Delete,
            exp.Drop,
            exp.Alter,
            exp.Create,
            exp.Command,
        )

        for node in parsed_query.walk():
            if isinstance(node, forbidden):
                return False, "Unsafe SQL operation detected."

        return True, "SQL query is safe."

    except Exception as error:
        return False, f"Invalid SQL syntax: {error}"
from app.database.connection import get_readonly_connection


def execute_sql(sql_query):
    """
    Execute a validated SQL query using a read-only connection.
    """

    connection = get_readonly_connection()

    try:
        cursor = connection.execute(sql_query)
        results = cursor.fetchall()

        return [dict(row) for row in results]

    except Exception as error:
        raise RuntimeError(f"SQL execution failed: {error}")

    finally:
        connection.close()
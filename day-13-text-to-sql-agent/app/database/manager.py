from app.database.connection import get_connection
import re


# Allowed SQLite column types
ALLOWED_TYPES = {
    "INTEGER",
    "TEXT",
    "REAL",
    "BLOB",
    "NUMERIC"
}


def validate_identifier(name):
    """
    Validate table and column names.
    """

    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
        raise ValueError(f"Invalid identifier: {name}")

    return name


def create_table(table_name, columns):
    """
    Create a table dynamically.

    columns format:
    {
        "name": "TEXT",
        "age": "INTEGER"
    }
    """

    validate_identifier(table_name)

    if not columns:
        raise ValueError("At least one column is required")

    column_definitions = []

    for column_name, data_type in columns.items():

        validate_identifier(column_name)

        data_type = data_type.upper()

        if data_type not in ALLOWED_TYPES:
            raise ValueError(f"Unsupported data type: {data_type}")

        column_definitions.append(
            f'"{column_name}" {data_type}'
        )

    query = f'''
        CREATE TABLE IF NOT EXISTS "{table_name}"
        ({", ".join(column_definitions)})
    '''

    connection = get_connection()

    try:
        connection.execute(query)
        connection.commit()

        return f"Table '{table_name}' created successfully!"

    finally:
        connection.close()


def insert_record(table_name, record):
    """
    Insert a record into an existing table.
    """

    validate_identifier(table_name)

    if not record:
        raise ValueError("Record cannot be empty")

    for column in record:
        validate_identifier(column)

    columns = list(record.keys())

    column_names = ", ".join(
        f'"{column}"' for column in columns
    )

    placeholders = ", ".join(["?"] * len(columns))

    query = f'''
        INSERT INTO "{table_name}"
        ({column_names})
        VALUES ({placeholders})
    '''

    connection = get_connection()

    try:
        cursor = connection.execute(
            query,
            list(record.values())
        )

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_tables():
    """
    Retrieve all user-created tables.
    """

    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
            ORDER BY name
        """)

        return [row["name"] for row in cursor.fetchall()]

    finally:
        connection.close()


def get_table_schema(table_name):
    """
    Retrieve table column information.
    """

    validate_identifier(table_name)

    connection = get_connection()

    try:
        cursor = connection.execute(
            f'PRAGMA table_info("{table_name}")'
        )

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()


def get_table_data(table_name, limit=100):
    """
    Retrieve records from a table.
    """

    validate_identifier(table_name)

    if table_name not in get_tables():
        raise ValueError("Table does not exist")

    if not isinstance(limit, int) or not 1 <= limit <= 1000:
        raise ValueError("Limit must be between 1 and 1000")

    connection = get_connection()

    try:
        cursor = connection.execute(
            f'SELECT * FROM "{table_name}" LIMIT ?',
            (limit,)
        )

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()
def get_database_schema():

    tables = get_tables()

    schema_description = ""

    for table in tables:

        columns = get_table_schema(table)

        schema_description += f"\nTable: {table}\n"

        for column in columns:

            schema_description += (
                f"- {column['name']} "
                f"({column['type']})\n"
            )

    return schema_description
import sqlite3
from db_config import get_db


def get_tables_and_columns():
    conn = sqlite3.connect(get_db())
    cursor = conn.cursor()

    schema = {}

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    for table in tables:
        table_name = table[0]
        cursor.execute(f"PRAGMA table_info({table_name});")
        cols = [col[1] for col in cursor.fetchall()]
        schema[table_name] = cols

    conn.close()
    return schema


def explain_schema():
    schema = get_tables_and_columns()

    explanation = "Database contains:\n\n"

    for table, cols in schema.items():
        explanation += f"Table: {table}\n"
        explanation += "Columns:\n"
        for col in cols:
            explanation += f"- {col}\n"
        explanation += "\n"

    return explanation
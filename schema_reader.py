import sqlite3
from db_config import get_db


def get_schema():
    db_path = get_db()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    schema_text = ""

    for table in tables:
        table_name = table[0]

        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = cursor.fetchall()

        col_names = [col[1] for col in columns]

        schema_text += f"Table: {table_name}\n"
        schema_text += f"Columns: {', '.join(col_names)}\n\n"

    conn.close()
    return schema_text


if __name__ == "__main__":
    print(get_schema())
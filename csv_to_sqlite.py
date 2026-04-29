import pandas as pd
import sqlite3
import os


def csv_to_sqlite(file):
    db_path = "uploaded.db"

    df = pd.read_csv(file)
    table_name = os.path.splitext(file.name)[0]

    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()

    return db_path, table_name
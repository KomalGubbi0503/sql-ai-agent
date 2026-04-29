import sqlite3


def clean_sql(sql):
    sql = sql.strip()
    if ";" in sql:
        sql = sql.split(";")[0] + ";"
    return sql


def validate_query(sql):
    sql_lower = sql.strip().lower()

    if sql_lower.startswith("drop"):
        return "CONFIRM", "Drop operation requires confirmation"

    if sql_lower.startswith("alter"):
        return "CONFIRM", "Alter operation requires confirmation"

    if sql_lower.startswith("create"):
        return True, "Valid"

    if sql_lower.startswith("delete"):
        if "where" not in sql_lower:
            return False, "DELETE requires WHERE clause"

    if sql_lower.startswith("update"):
        if "where" not in sql_lower:
            return False, "UPDATE requires WHERE clause"

    return True, "Valid"


def execute_query(sql):
    conn = sqlite3.connect("ecommerce.db")
    cursor = conn.cursor()

    try:
        sql = clean_sql(sql)

        # -------- DEBUG PRINT --------
        print("Executing SQL:", sql)

        cursor.execute(sql)

        if sql.lower().startswith("select"):
            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()
            result = [dict(zip(columns, row)) for row in rows]
        else:
            conn.commit()
            affected = cursor.rowcount
            result = f"Query executed successfully ({affected} rows affected)"

    except Exception as e:
        result = f"Error: {str(e)}"

    conn.close()
    return result


def safe_execute(sql, force=False):
    status, msg = validate_query(sql)

    if status is False:
        return msg

    if status == "CONFIRM" and not force:
        return "CONFIRM_REQUIRED"

    return execute_query(sql)
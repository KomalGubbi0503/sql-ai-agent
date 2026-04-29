from intent_and_safety import detect_intent
from llm_sql import generate_sql
from db_executor import safe_execute
from schema_utils import explain_schema


def is_raw_sql(text):
    text = text.strip().lower()
    keywords = ["select", "update", "delete", "insert", "drop", "alter", "create"]
    return any(text.startswith(k) for k in keywords)


def run_agent(user_input):
    intent = detect_intent(user_input)

    # Block raw SQL
    if is_raw_sql(user_input):
        return "Security policy: Direct SQL execution is restricted in user mode."

    # Schema
    if intent == "SCHEMA_EXPLAIN":
        return explain_schema()

    # Dangerous
    if intent == "DANGEROUS":
        return "Request blocked: potentially dangerous operation."

    # Generate SQL
    sql = generate_sql(user_input)

    if isinstance(sql, str) and sql.startswith("Error"):
        return sql

    #  ONLY SQL
    if intent == "SQL_ONLY":
        return {"sql": sql, "result": None}

    #  SQL + RESULT
    if intent == "SQL_WITH_TEXT":
        result = safe_execute(sql)
        return {"sql": sql, "result": result}

    #  NORMAL → ONLY RESULT
    return safe_execute(sql)
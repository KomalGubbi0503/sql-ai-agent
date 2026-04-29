def detect_intent(text):
    text = text.lower()

    if any(k in text for k in ["drop", "delete database"]):
        return "DANGEROUS"

    if any(k in text for k in ["schema", "tables", "database", "structure", "explain"]):
        return "SCHEMA_EXPLAIN"

    # 👉 ONLY SQL (no execution)
    if any(k in text for k in ["only sql", "only query"]):
        return "SQL_ONLY"

    # 👉 SQL + RESULT
    if any(k in text for k in ["give sql", "sql for", "give query"]):
        return "SQL_WITH_TEXT"

    return "NORMAL"
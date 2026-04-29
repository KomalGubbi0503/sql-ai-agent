import os
import re
import requests
from dotenv import load_dotenv
from schema_reader import get_schema

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")


def optimize_sql(sql):
    sql = " ".join(sql.strip().split())
    if not sql.endswith(";"):
        sql += ";"
    return sql


def clean_group_by(sql):
    sql_upper = sql.upper()

    if "GROUP BY" in sql_upper and "COUNT" in sql_upper:
        parts = sql.split("GROUP BY")

        if len(parts) > 1:
            before = parts[0]
            after = parts[1]

            first_col = after.split(",")[0]
            rest = after.split("ORDER BY")

            if len(rest) > 1:
                sql = before + "GROUP BY " + first_col + " ORDER BY " + rest[1]

    return sql


def format_sql(sql):
    sql = sql.strip().rstrip(";")

    keywords = [
        "SELECT", "FROM", "JOIN", "WHERE",
        "GROUP BY", "ORDER BY", "LIMIT"
    ]

    for kw in keywords:
        sql = re.sub(rf"\b{kw}\b", f"\n{kw}", sql, flags=re.IGNORECASE)

    sql = re.sub(r"\bON\b", "\n    ON", sql, flags=re.IGNORECASE)

    lines = [line.strip() for line in sql.split("\n") if line.strip()]
    return "\n".join(lines) + ";"


def extract_sql(content):
    sql = content.strip()

    # remove markdown blocks
    if "```" in sql:
        parts = sql.split("```")
        if len(parts) > 1:
            sql = parts[1]

    sql_upper = sql.upper()

    # find start of SQL
    for keyword in ["SELECT", "UPDATE", "INSERT", "DELETE", "CREATE", "ALTER"]:
        if keyword in sql_upper:
            sql = sql[sql_upper.find(keyword):]
            break

    # remove explanation text
    if "EXPLANATION" in sql.upper():
        sql = re.split(r"EXPLANATION", sql, flags=re.IGNORECASE)[0]

    # keep only first statement
    if ";" in sql:
        sql = sql[:sql.find(";") + 1]

    return sql.strip()


def generate_sql(user_query):
    schema = get_schema()

    prompt = f"""
You are an expert SQL developer.

Database schema:
{schema}

Rules:
- Use only given tables and columns
- Use proper JOINs when needed
- Prefer human-readable columns (city, state)
- Always use clear aliases (total_orders, total_revenue)
- Avoid selecting raw IDs unless necessary
- Use aggregation correctly
- Avoid unnecessary GROUP BY columns
- SQLite syntax only
- Never use DROP or TRUNCATE
- Return ONLY SQL query
- Do NOT include explanation
- Do NOT include comments
- Do NOT use markdown (no ```)
- Always use only tables and columns from schema
- If schema does not support query, return "Schema mismatch"

User question:
{user_query}
"""

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "meta-llama/llama-3-8b-instruct",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0
    }

    try:
        response = requests.post(url, headers=headers, json=data)

        if response.status_code != 200:
            print(response.text)
            return "Error: API request failed"

        result = response.json()

        if "choices" not in result:
            print(result)
            return "Error: Invalid LLM response"

        content = result["choices"][0]["message"]["content"]

        # --- STRICT CLEANING ---
        sql = extract_sql(content)

        # --- IMPROVEMENTS ---
        sql = clean_group_by(sql)
        sql = optimize_sql(sql)
        sql = format_sql(sql)

        return sql

    except Exception as e:
        return f"Error generating SQL: {str(e)}"
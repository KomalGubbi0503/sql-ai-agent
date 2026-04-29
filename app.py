import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from agent_pipeline import run_agent
from db_executor import safe_execute
from db_config import set_db, get_db
from csv_to_sqlite import csv_to_sqlite

load_dotenv()
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

st.set_page_config(page_title="⚡ SQL AI Developer Agent", layout="wide")

# ---------- STYLE ----------
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top, #0f1117, #050608);
    color: white;
}
h1 {
    color: #00f5ff;
    text-align: center;
}
.stButton>button {
    background: linear-gradient(90deg, #00f5ff, #9d4edd);
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("# ⚡ SQL AI Developer Agent 🧠")
st.caption("AI-powered database assistant with schema awareness and security")

# ---------- SESSION ----------
if "is_admin" not in st.session_state:
    st.session_state.is_admin = False

if "auth_done" not in st.session_state:
    st.session_state.auth_done = False

# ---------- SIDEBAR ----------
st.sidebar.title("📂 Data Source")

# Upload SQLite DB
db_file = st.sidebar.file_uploader("Upload SQLite DB", type=["db"])
if db_file:
    with open("uploaded.db", "wb") as f:
        f.write(db_file.read())
    set_db("uploaded.db")
    st.sidebar.success("SQLite DB Loaded")

# Upload CSV
csv_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])
if csv_file:
    db_path, table = csv_to_sqlite(csv_file)
    set_db(db_path)
    st.sidebar.success(f"CSV converted → table: {table}")

# Show active DB
st.sidebar.info(f"Active DB: {get_db()}")

# ---------- ADMIN TOGGLE ----------
admin_toggle = st.sidebar.toggle(
    "Admin Mode",
    value=st.session_state.is_admin
)

if admin_toggle:
    st.session_state.is_admin = True

# ---------- ADMIN LOGIN ----------
if st.session_state.is_admin and not st.session_state.auth_done:
    pwd = st.sidebar.text_input("Enter Admin Password", type="password")

    if pwd:
        if pwd == ADMIN_PASSWORD:
            st.session_state.auth_done = True
            st.sidebar.success("Admin unlocked")
        else:
            st.sidebar.error("Wrong password")

# ---------- USER MODE ----------
if not st.session_state.is_admin or not st.session_state.auth_done:
    st.subheader("User Mode")

    query = st.text_input("💬 Ask your query")

    if st.button("Execute"):
        if not get_db():
            st.warning("Please upload a database first.")
        elif query:
            output = run_agent(query)

            if isinstance(output, dict):
                st.subheader("Generated SQL")
                st.code(output["sql"], language="sql")

                if output["result"] is not None:
                    if isinstance(output["result"], list):
                        if len(output["result"]) == 0:
                            st.info("No data returned for this query.")
                        else:
                            df = pd.DataFrame(output["result"])
                            st.dataframe(df, use_container_width=True)
                    else:
                        if isinstance(output["result"], str) and (
                            "Error" in output["result"] or "Security policy" in output["result"]
                        ):
                            st.error(output["result"])
                        else:
                            st.write(output["result"])

            elif isinstance(output, list):
                if len(output) == 0:
                    st.info("No data returned for this query.")
                else:
                    df = pd.DataFrame(output)
                    st.dataframe(df, use_container_width=True)

            else:
                if isinstance(output, str) and (
                    "Error" in output or "Security policy" in output
                ):
                    st.error(output)
                else:
                    st.write(output)

# ---------- ADMIN MODE ----------
else:
    st.subheader("Admin Mode 🔴")

    user_input = st.text_area("Enter query or SQL command")

    def is_sql(text):
        text = text.strip().lower()
        keywords = ["select", "update", "delete", "insert", "drop", "alter", "create"]
        return any(text.startswith(k) for k in keywords)

    if st.button("Run"):
        if not get_db():
            st.warning("Please upload a database first.")
        elif user_input:

            # -------- RAW SQL --------
            if is_sql(user_input):
                result = safe_execute(user_input)

                if result == "CONFIRM_REQUIRED":
                    st.error("Dangerous operation requires confirmation")
                elif isinstance(result, str) and "Error" in result:
                    st.error(result)
                else:
                    st.success(result)

            # -------- NATURAL LANGUAGE --------
            else:
                output = run_agent(user_input)

                if isinstance(output, dict):
                    st.subheader("Generated SQL")
                    st.code(output["sql"], language="sql")

                    if output["result"] is not None:
                        if isinstance(output["result"], list):
                            if len(output["result"]) == 0:
                                st.info("No data returned for this query.")
                            else:
                                df = pd.DataFrame(output["result"])
                                st.dataframe(df, use_container_width=True)
                        else:
                            st.write(output["result"])

                elif isinstance(output, list):
                    if len(output) == 0:
                        st.info("No data returned for this query.")
                    else:
                        df = pd.DataFrame(output)
                        st.dataframe(df, use_container_width=True)

                else:
                    st.write(output)

    if st.button("Return to User Mode"):
        st.session_state.is_admin = False
        st.session_state.auth_done = False
        st.sidebar.success("Switched to User Mode")
        st.rerun()
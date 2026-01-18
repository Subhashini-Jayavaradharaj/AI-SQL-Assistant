import sqlite3
import pandas as pd

DB_PATH = "database/sample.db"

# ---------- SQL SAFETY CHECK ----------
def is_safe_sql(sql: str) -> bool:
    forbidden_keywords = [
        "DROP", "DELETE", "UPDATE",
        "INSERT", "ALTER", "TRUNCATE"
    ]
    sql_upper = sql.upper()
    return not any(keyword in sql_upper for keyword in forbidden_keywords)


# ---------- SQL EXECUTION ----------
def run_query(sql_query: str) -> pd.DataFrame:

    # Safety validation
    if not is_safe_sql(sql_query):
        raise ValueError(
            "Unsafe SQL detected. Only SELECT queries are allowed."
        )

    conn = sqlite3.connect(DB_PATH)

    try:
        df = pd.read_sql_query(sql_query, conn)
    finally:
        conn.close()

    return df

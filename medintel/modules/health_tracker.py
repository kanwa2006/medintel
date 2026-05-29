import sqlite3
import pandas as pd
from datetime import date

DB = "health_data.db"

# ---------- initialise -------------------------------------------------------

def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute(
        """CREATE TABLE IF NOT EXISTS health (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                entry_date TEXT,
                weight REAL,
                steps INTEGER,
                sleep REAL
            )"""
    )
    # Perform a dynamic migration in case health_data.db already exists without a username column
    cur.execute("PRAGMA table_info(health)")
    columns = [col[1] for col in cur.fetchall()]
    if "username" not in columns:
        cur.execute("ALTER TABLE health ADD COLUMN username TEXT DEFAULT 'admin'")
    conn.commit()
    conn.close()

# ---------- CRUD -------------------------------------------------------------

def save_entry(username: str, weight: float, steps: int, sleep: float):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO health (username, entry_date, weight, steps, sleep) VALUES (?,?,?,?,?)",
        (username, str(date.today()), weight, steps, sleep),
    )
    conn.commit()
    conn.close()


def load_entries(username: str):
    conn = sqlite3.connect(DB)
    rows = conn.execute(
        "SELECT entry_date, weight, steps, sleep FROM health WHERE username = ? ORDER BY entry_date DESC",
        (username,)
    ).fetchall()
    conn.close()
    return rows


def load_dataframe(username: str):
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query(
        "SELECT entry_date, weight, steps, sleep FROM health WHERE username = ? ORDER BY entry_date",
        conn,
        params=(username,)
    )
    conn.close()
    return df
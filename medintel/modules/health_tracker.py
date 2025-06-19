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
                entry_date TEXT,
                weight REAL,
                steps INTEGER,
                sleep REAL
            )"""
    )
    conn.commit()
    conn.close()

# ---------- CRUD -------------------------------------------------------------

def save_entry(weight: float, steps: int, sleep: float):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO health (entry_date, weight, steps, sleep) VALUES (?,?,?,?)",
        (str(date.today()), weight, steps, sleep),
    )
    conn.commit()
    conn.close()


def load_entries():
    conn = sqlite3.connect(DB)
    rows = conn.execute(
        "SELECT entry_date, weight, steps, sleep FROM health ORDER BY entry_date DESC"
    ).fetchall()
    conn.close()
    return rows


def load_dataframe():
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query(
        "SELECT entry_date, weight, steps, sleep FROM health ORDER BY entry_date",
        conn,
    )
    conn.close()
    return df
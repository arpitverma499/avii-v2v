"""
database.py
Lightweight SQLite persistence for ReBloom. Stores profile snapshots and
progress history so a user's dashboard reflects saved sessions across runs.
"""

import sqlite3
import os
import json
import time

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "database", "rebloom.db")


def _ensure_dir():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)


def get_connection():
    _ensure_dir()
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at REAL,
            name TEXT,
            previous_role TEXT,
            industry TEXT,
            desired_role TEXT,
            confidence_score INTEGER,
            resume_score INTEGER,
            data_json TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_profile_snapshot(name, previous_role, industry, desired_role,
                           confidence_score, resume_score, data: dict):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """INSERT INTO profiles
           (created_at, name, previous_role, industry, desired_role,
            confidence_score, resume_score, data_json)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (time.time(), name, previous_role, industry, desired_role,
         confidence_score, resume_score, json.dumps(data)),
    )
    conn.commit()
    conn.close()


def get_latest_profile():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM profiles ORDER BY id DESC LIMIT 1")
    row = cur.fetchone()
    conn.close()
    if not row:
        return None
    cols = ["id", "created_at", "name", "previous_role", "industry",
            "desired_role", "confidence_score", "resume_score", "data_json"]
    record = dict(zip(cols, row))
    record["data"] = json.loads(record.pop("data_json"))
    return record


def get_history(limit=10):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT created_at, confidence_score, resume_score FROM profiles ORDER BY id ASC LIMIT ?",
        (limit,),
    )
    rows = cur.fetchall()
    conn.close()
    return rows

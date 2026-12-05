
import sqlite3
import json
from pathlib import Path
from datetime import datetime, timezone


# Store the database in the project root
DB_PATH = Path(__file__).resolve().parent.parent / "recon.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS interactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                status TEXT,
                risk_level TEXT,
                approval_status TEXT,
                final_message TEXT,
                next_steps TEXT,
                original_ai_answer TEXT,
                ai_answer_verified INTEGER,
                policy_sources TEXT,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()


def save_interaction(question, result):

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO interactions (
                question,
                status,
                risk_level,
                approval_status,
                final_message,
                next_steps,
                original_ai_answer,
                ai_answer_verified,
                policy_sources,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            question,
            result["status"],
            result["risk_level"],
            result["approval_status"],
            result["final_message"],
            json.dumps(result["next_steps"]),
            result["original_ai_answer"],
            int(result["ai_answer_verified"]),
            json.dumps(result["policy_sources"]),
            datetime.now(timezone.utc).isoformat()
        ))

        connection.commit()


def get_history(limit=50):

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT *
            FROM interactions
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

        history = []

        for row in rows:
            item = dict(row)

            item["next_steps"] = json.loads(item["next_steps"])
            item["policy_sources"] = json.loads(item["policy_sources"])
            item["ai_answer_verified"] = bool(
                item["ai_answer_verified"]
            )

            history.append(item)

        return history

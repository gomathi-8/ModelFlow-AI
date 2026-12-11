import sqlite3
import json

from pathlib import Path
from datetime import datetime, timezone


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_DIR = PROJECT_ROOT / "database"
DB_PATH = DATABASE_DIR / "prediction_logs.db"


def get_connection():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_logs():

    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS prediction_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                input_data TEXT NOT NULL,
                prediction TEXT NOT NULL,
                model_name TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)


def log_prediction(input_data, prediction, model_name, status="success"):

    initialize_logs()

    timestamp = datetime.now(timezone.utc).isoformat()

    with get_connection() as conn:
        conn.execute("""
            INSERT INTO prediction_logs
            (timestamp, input_data, prediction, model_name, status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            timestamp,
            json.dumps(input_data),
            str(prediction),
            str(model_name),
            status
        ))


def get_prediction_logs(limit=500):

    initialize_logs()

    with get_connection() as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT id, timestamp, input_data, prediction,
                   model_name, status
            FROM prediction_logs
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

    return [dict(row) for row in rows]


def get_monitoring_summary():

    initialize_logs()

    with get_connection() as conn:

        total = conn.execute("""
            SELECT COUNT(*) FROM prediction_logs
        """).fetchone()[0]

        successful = conn.execute("""
            SELECT COUNT(*) FROM prediction_logs
            WHERE status = 'success'
        """).fetchone()[0]

        failed = conn.execute("""
            SELECT COUNT(*) FROM prediction_logs
            WHERE status != 'success'
        """).fetchone()[0]

        return {
            "total_requests": total,
            "successful_requests": successful,
            "failed_requests": failed
        }
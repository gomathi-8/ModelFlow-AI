import sqlite3
import shutil
import re

from pathlib import Path
from datetime import datetime


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_DIR = PROJECT_ROOT / "database"
REGISTRY_DIR = PROJECT_ROOT / "models" / "registry"
DB_PATH = DATABASE_DIR / "model_registry.db"


def get_connection():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    REGISTRY_DIR.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DB_PATH)


def initialize_registry():

    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS models (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                model_name TEXT NOT NULL,
                version INTEGER NOT NULL,
                algorithm TEXT NOT NULL,
                task TEXT NOT NULL,
                score REAL,
                model_path TEXT NOT NULL,
                created_at TEXT NOT NULL,
                UNIQUE(model_name, version)
            )
        """)


def register_model(model_name, algorithm, task, score, source_path):

    initialize_registry()

    source = Path(source_path)

    if not source.exists():
        raise FileNotFoundError("Trained model file was not found.")

    clean_name = re.sub(
        r"[^a-zA-Z0-9_-]+", "_", model_name.strip()
    ).strip("_")

    if not clean_name:
        raise ValueError("Please enter a valid model name.")

    with get_connection() as conn:

        row = conn.execute(
            "SELECT MAX(version) FROM models WHERE model_name = ?",
            (clean_name,)
        ).fetchone()

        version = (row[0] or 0) + 1

        filename = f"{clean_name}_v{version}.joblib"
        destination = REGISTRY_DIR / filename

        shutil.copy2(source, destination)

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn.execute("""
            INSERT INTO models
            (model_name, version, algorithm, task, score,
             model_path, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            clean_name,
            version,
            algorithm,
            task,
            float(score),
            str(destination),
            created_at
        ))

    return version


def get_registered_models():

    initialize_registry()

    with get_connection() as conn:
        rows = conn.execute("""
            SELECT id, model_name, version, algorithm, task,
                   score, model_path, created_at
            FROM models
            ORDER BY id DESC
        """).fetchall()

    columns = [
        "ID", "Model Name", "Version", "Algorithm",
        "Task", "Score", "Model Path", "Created At"
    ]

    import pandas as pd

    return pd.DataFrame(rows, columns=columns)
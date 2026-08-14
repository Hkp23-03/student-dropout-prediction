import sqlite3
from datetime import datetime

DB_PATH = "predictions.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            sem1_enrolled INTEGER, sem1_approved INTEGER, sem1_grade REAL, sem1_evaluations INTEGER,
            sem2_enrolled INTEGER, sem2_approved INTEGER, sem2_grade REAL, sem2_evaluations INTEGER,
            tuition_up_to_date INTEGER, age INTEGER,
            prediction TEXT, risk_score REAL
        )
    """)
    conn.commit()
    conn.close()

def save_prediction(data: dict, prediction: str, risk_score: float):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO predictions (
            timestamp, sem1_enrolled, sem1_approved, sem1_grade, sem1_evaluations,
            sem2_enrolled, sem2_approved, sem2_grade, sem2_evaluations,
            tuition_up_to_date, age, prediction, risk_score
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        data["sem1_enrolled"], data["sem1_approved"], data["sem1_grade"], data["sem1_evaluations"],
        data["sem2_enrolled"], data["sem2_approved"], data["sem2_grade"], data["sem2_evaluations"],
        data["tuition_up_to_date"], data["age"], prediction, risk_score
    ))
    conn.commit()
    conn.close()

def get_all_predictions():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM predictions ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def count_predictions():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM predictions")
    count = cursor.fetchone()[0]
    conn.close()
    return count
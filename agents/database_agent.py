import sqlite3
import json
from typing import Dict, Any

class DatabaseAgent:
    def __init__(self, db_name: str = "job_screening.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS candidates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS matches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                job_id INTEGER,
                candidate_id INTEGER,
                match_score REAL,
                match_details TEXT,
                FOREIGN KEY(job_id) REFERENCES jobs(id),
                FOREIGN KEY(candidate_id) REFERENCES candidates(id)
            )
        """)
        self.conn.commit()

    def store_job(self, job_data: Dict[str, Any]) -> int:
        self.cursor.execute("INSERT INTO jobs (data) VALUES (?)", (json.dumps(job_data),))
        self.conn.commit()
        return self.cursor.lastrowid

    def store_candidate(self, candidate_data: Dict[str, Any]) -> int:
        self.cursor.execute("INSERT INTO candidates (data) VALUES (?)", (json.dumps(candidate_data),))
        self.conn.commit()
        return self.cursor.lastrowid

    def store_match_result(
        self,
        job_id: int,
        candidate_id: int,
        match_score: float,
        match_details: Dict[str, Any]
    ) -> int:
        self.cursor.execute("""
            INSERT INTO matches (job_id, candidate_id, match_score, match_details)
            VALUES (?, ?, ?, ?)
        """, (job_id, candidate_id, match_score, json.dumps(match_details)))
        self.conn.commit()
        return self.cursor.lastrowid

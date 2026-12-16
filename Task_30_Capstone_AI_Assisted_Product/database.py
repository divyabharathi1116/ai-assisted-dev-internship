import json
import os
import sqlite3
from datetime import datetime, timezone

DEFAULT_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "career_advisor.db")


def get_connection(db_path=None):
    """Open a SQLite connection with row access by column name."""
    target_path = db_path or os.environ.get("DATABASE_PATH", DEFAULT_DB_PATH)
    conn = sqlite3.connect(target_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path=None):
    """Create database tables if they do not exist."""
    conn = get_connection(db_path)
    try:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS student_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                stream TEXT NOT NULL,
                interest TEXT NOT NULL,
                budget TEXT NOT NULL,
                percentage REAL NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS roadmaps (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id INTEGER NOT NULL,
                pathway_title TEXT NOT NULL,
                degree_options_json TEXT NOT NULL,
                target_roles_json TEXT NOT NULL,
                entrance_exams_json TEXT NOT NULL,
                roadmap_steps_json TEXT NOT NULL,
                skills_json TEXT NOT NULL,
                eligibility_note TEXT NOT NULL,
                budget_tip TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (profile_id) REFERENCES student_profiles(id) ON DELETE CASCADE
            );
            """
        )
        conn.commit()
    finally:
        conn.close()


def save_roadmap(roadmap_data, db_path=None):
    """Save a validated student profile and generated roadmap. Returns the new roadmap ID."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    conn = get_connection(db_path)
    try:
        cur = conn.execute(
            """
            INSERT INTO student_profiles (student_name, stream, interest, budget, percentage, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                roadmap_data["student_name"],
                roadmap_data["stream"],
                roadmap_data["interest"],
                roadmap_data["budget"],
                roadmap_data["percentage"],
                now,
            ),
        )
        profile_id = cur.lastrowid

        cur2 = conn.execute(
            """
            INSERT INTO roadmaps (
                profile_id, pathway_title, degree_options_json, target_roles_json,
                entrance_exams_json, roadmap_steps_json, skills_json,
                eligibility_note, budget_tip, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                profile_id,
                roadmap_data["pathway_title"],
                json.dumps(roadmap_data["degree_options"]),
                json.dumps(roadmap_data["target_roles"]),
                json.dumps(roadmap_data["entrance_exams"]),
                json.dumps(roadmap_data["roadmap_steps"]),
                json.dumps(roadmap_data["skills"]),
                roadmap_data["eligibility_note"],
                roadmap_data["budget_tip"],
                now,
            ),
        )
        conn.commit()
        return cur2.lastrowid
    finally:
        conn.close()


def get_roadmap_by_id(roadmap_id, db_path=None):
    """Fetch a single saved roadmap joined with its student profile, or None if not found."""
    conn = get_connection(db_path)
    try:
        row = conn.execute(
            """
            SELECT r.id, r.pathway_title, r.degree_options_json, r.target_roles_json,
                   r.entrance_exams_json, r.roadmap_steps_json, r.skills_json,
                   r.eligibility_note, r.budget_tip, r.created_at,
                   p.student_name, p.stream, p.interest, p.budget, p.percentage
            FROM roadmaps r
            JOIN student_profiles p ON p.id = r.profile_id
            WHERE r.id = ?
            """,
            (roadmap_id,),
        ).fetchone()
        if row is None:
            return None
        return {
            "id": row["id"],
            "student_name": row["student_name"],
            "stream": row["stream"],
            "interest": row["interest"],
            "budget": row["budget"],
            "percentage": row["percentage"],
            "pathway_title": row["pathway_title"],
            "degree_options": json.loads(row["degree_options_json"]),
            "target_roles": json.loads(row["target_roles_json"]),
            "entrance_exams": json.loads(row["entrance_exams_json"]),
            "roadmap_steps": json.loads(row["roadmap_steps_json"]),
            "skills": json.loads(row["skills_json"]),
            "eligibility_note": row["eligibility_note"],
            "budget_tip": row["budget_tip"],
            "created_at": row["created_at"],
            "disclaimer": (
                "Rule-based guidance only: verify college eligibility rules, fees, and entrance dates on official websites."
            ),
        }
    finally:
        conn.close()


def list_recent_roadmaps(limit=10, db_path=None):
    """Return recent saved roadmap summaries ordered newest first."""
    conn = get_connection(db_path)
    try:
        rows = conn.execute(
            """
            SELECT r.id, r.pathway_title, r.created_at, p.student_name, p.stream, p.interest, p.percentage
            FROM roadmaps r
            JOIN student_profiles p ON p.id = r.profile_id
            ORDER BY r.id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()

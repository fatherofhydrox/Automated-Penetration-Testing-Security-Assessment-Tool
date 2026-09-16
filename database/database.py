import sqlite3
from pathlib import Path


DATABASE_DIR = Path("database")
DATABASE_DIR.mkdir(exist_ok=True)

DATABASE = DATABASE_DIR / "findings.db"


def initialize_database():

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS findings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            target TEXT NOT NULL,
            tool TEXT NOT NULL,
            vulnerability TEXT,
            severity TEXT,
            description TEXT,
            evidence TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def add_finding(
    target,
    tool,
    vulnerability,
    severity,
    description,
    evidence
):

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO findings
        (target, tool, vulnerability, severity, description, evidence)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        target,
        tool,
        vulnerability,
        severity,
        description,
        evidence
    ))

    connection.commit()
    connection.close()


def get_findings():

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            target,
            tool,
            vulnerability,
            severity,
            description,
            evidence,
            timestamp
        FROM findings
        ORDER BY id DESC
    """)

    findings = cursor.fetchall()

    connection.close()

    return findings
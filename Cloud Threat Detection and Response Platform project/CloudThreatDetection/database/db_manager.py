
import sqlite3
from pathlib import Path

# Find the root project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database file location
DB_FILE = BASE_DIR / "database" / "security_alerts.db"


def get_connection():
    """
    Create and return a SQLite database connection.
    """

    connection = sqlite3.connect(DB_FILE)

    # Return rows as dictionary-like objects
    connection.row_factory = sqlite3.Row

    return connection


def create_tables():
    """
    Create the security_alerts table if it does not exist.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_alerts (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            alert_id TEXT UNIQUE,

            rule_id TEXT,

            threat_name TEXT,

            description TEXT,

            severity TEXT,

            user TEXT,

            ip_address TEXT,

            resource TEXT,

            event_type TEXT,

            timestamp TEXT,

            prediction TEXT,

            anomaly_score REAL,

            status TEXT DEFAULT 'OPEN',

            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()

    connection.close()

    print("Security alerts table created successfully.")


if __name__ == "__main__":

    create_tables()

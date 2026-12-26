
from database.db_manager import get_connection


def create_response_table():
    """
    Create a table to store incident response history.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incident_responses (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            alert_id TEXT NOT NULL,

            action TEXT NOT NULL,

            target TEXT,

            result TEXT,

            message TEXT,

            executed_at TEXT DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(alert_id)
                REFERENCES security_alerts(alert_id)
        )
    """)

    # Enable SQLite foreign key checking for this connection
    cursor.execute("PRAGMA foreign_keys = ON")

    connection.commit()

    connection.close()

    print("Incident response table created successfully.")


def save_response(alert_id, response_result):
    """
    Save a response action into SQLite.
    """

    connection = get_connection()

    # Enable foreign key checking
    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO incident_responses (

            alert_id,
            action,
            target,
            result,
            message

        )
        VALUES (?, ?, ?, ?, ?)
    """, (

        alert_id,

        response_result.get("action", "UNKNOWN"),

        response_result.get("target"),

        "SUCCESS" if response_result.get("success") else "FAILED",

        response_result.get("message")

    ))

    connection.commit()

    connection.close()

    print("Response action saved into SQLite.")


def get_response_history(alert_id):
    """
    Retrieve all response actions for an alert.
    """

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM incident_responses
        WHERE alert_id = ?
        ORDER BY id DESC
    """, (alert_id,))

    records = cursor.fetchall()

    connection.close()

    return [dict(record) for record in records]

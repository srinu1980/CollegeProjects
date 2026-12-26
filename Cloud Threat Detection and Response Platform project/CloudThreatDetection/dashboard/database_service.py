
import sqlite3

from pathlib import Path

import pandas as pd


# Locate project root
BASE_DIR = Path(__file__).resolve().parent.parent

# SQLite database path
DB_FILE = BASE_DIR / "database" / "security_alerts.db"


def get_connection():

    """
    Create SQLite database connection.
    """

    connection = sqlite3.connect(DB_FILE)

    connection.row_factory = sqlite3.Row

    return connection


def get_all_alerts():

    """
    Retrieve all security alerts.
    """

    connection = get_connection()

    query = """
        SELECT *
        FROM security_alerts
        ORDER BY id DESC
    """

    df = pd.read_sql_query(query, connection)

    connection.close()

    return df


def get_alert_statistics():

    """
    Retrieve security alert statistics.
    """

    connection = get_connection()

    cursor = connection.cursor()

    # Total alerts
    cursor.execute("""
        SELECT COUNT(*)
        FROM security_alerts
    """)

    total_alerts = cursor.fetchone()[0]

    # Critical alerts
    cursor.execute("""
        SELECT COUNT(*)
        FROM security_alerts
        WHERE severity = 'CRITICAL'
    """)

    critical_alerts = cursor.fetchone()[0]

    # High alerts
    cursor.execute("""
        SELECT COUNT(*)
        FROM security_alerts
        WHERE severity = 'HIGH'
    """)

    high_alerts = cursor.fetchone()[0]

    # Open alerts
    cursor.execute("""
        SELECT COUNT(*)
        FROM security_alerts
        WHERE status = 'OPEN'
    """)

    open_alerts = cursor.fetchone()[0]

    # Resolved alerts
    cursor.execute("""
        SELECT COUNT(*)
        FROM security_alerts
        WHERE status = 'RESOLVED'
    """)

    resolved_alerts = cursor.fetchone()[0]

    connection.close()

    return {
        "total_alerts": total_alerts,
        "critical_alerts": critical_alerts,
        "high_alerts": high_alerts,
        "open_alerts": open_alerts,
        "resolved_alerts": resolved_alerts
    }


def update_alert_status(alert_id, status):

    """
    Update security alert status.
    """

    allowed_statuses = [
        "OPEN",
        "INVESTIGATING",
        "RESOLVED"
    ]

    status = status.upper()

    if status not in allowed_statuses:

        return False

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE security_alerts
        SET status = ?
        WHERE alert_id = ?
    """, (status, alert_id))

    connection.commit()

    updated_rows = cursor.rowcount

    connection.close()

    return updated_rows > 0


def get_response_history():

    """
    Retrieve incident response history.
    """

    connection = get_connection()

    query = """
        SELECT
            id,
            alert_id,
            action,
            target,
            result,
            message,
            executed_at
        FROM incident_responses
        ORDER BY id DESC
    """

    df = pd.read_sql_query(query, connection)

    connection.close()

    return df

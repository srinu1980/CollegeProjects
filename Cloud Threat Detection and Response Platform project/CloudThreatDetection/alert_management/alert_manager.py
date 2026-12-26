
import uuid

from database.db_manager import (
    get_connection,
    create_tables
)


class AlertManager:

    def __init__(self):

        # Ensure database table exists
        create_tables()


    def save_alert(self, alert):
        """
        Save a detected security alert into SQLite.
        """

        connection = get_connection()

        cursor = connection.cursor()

        # Generate a unique alert ID
        unique_alert_id = str(uuid.uuid4())

        try:

            cursor.execute("""
                INSERT INTO security_alerts (

                    alert_id,
                    rule_id,
                    threat_name,
                    description,
                    severity,
                    user,
                    ip_address,
                    resource,
                    event_type,
                    timestamp,
                    prediction,
                    anomaly_score,
                    status

                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (

                unique_alert_id,

                alert.get("rule_id"),

                alert.get("threat_name"),

                alert.get("description"),

                alert.get("severity", "MEDIUM"),

                alert.get("user"),

                alert.get("ip_address"),

                alert.get("resource"),

                alert.get("event_type"),

                alert.get("timestamp"),

                alert.get("prediction"),

                alert.get("anomaly_score"),

                alert.get("status", "OPEN")

            ))

            connection.commit()

            print(
                f"Alert saved successfully: {unique_alert_id}"
            )

            return unique_alert_id

        except Exception as error:

            connection.rollback()

            print("Error saving alert:", error)

            return None

        finally:

            connection.close()


    def get_all_alerts(self):
        """
        Retrieve all security alerts.
        """

        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM security_alerts
            ORDER BY id DESC
        """)

        alerts = cursor.fetchall()

        connection.close()

        return [dict(alert) for alert in alerts]


    def get_alerts_by_severity(self, severity):
        """
        Retrieve alerts based on severity.
        """

        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM security_alerts
            WHERE severity = ?
            ORDER BY id DESC
        """, (severity.upper(),))

        alerts = cursor.fetchall()

        connection.close()

        return [dict(alert) for alert in alerts]


    def update_alert_status(self, alert_id, status):
        """
        Update an alert's investigation status.
        """

        allowed_statuses = [
            "OPEN",
            "INVESTIGATING",
            "RESOLVED"
        ]

        status = status.upper()

        if status not in allowed_statuses:

            print("Invalid alert status.")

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

        if updated_rows > 0:

            print("Alert status updated successfully.")

            return True

        print("Alert not found.")

        return False


    def get_threat_statistics(self):
        """
        Generate security alert statistics.
        """

        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT severity, COUNT(*) AS total
            FROM security_alerts
            GROUP BY severity
        """)

        severity_statistics = cursor.fetchall()

        cursor.execute("""
            SELECT status, COUNT(*) AS total
            FROM security_alerts
            GROUP BY status
        """)

        status_statistics = cursor.fetchall()

        connection.close()

        return {
            "severity": [
                dict(row) for row in severity_statistics
            ],
            "status": [
                dict(row) for row in status_statistics
            ]
        }

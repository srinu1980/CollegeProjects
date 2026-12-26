
from alert_management.alert_manager import AlertManager

from response.response_engine import IncidentResponseEngine

from response.response_logger import get_response_history


# Initialize alert management
alert_manager = AlertManager()

# Initialize incident response engine
response_engine = IncidentResponseEngine()


# Sample CRITICAL security alert
sample_alert = {

    "rule_id": "R001",

    "threat_name": "Brute Force Attack",

    "description": "Multiple failed login attempts detected.",

    "severity": "CRITICAL",

    "user": "admin",

    "ip_address": "192.168.1.100",

    "resource": "IAM_SERVICE",

    "event_type": "FAILED_LOGIN",

    "timestamp": "2026-12-24T10:30:00",

    "status": "OPEN"
}


# Step 1: Save alert in SQLite
print("\nSTEP 1: Saving Security Alert")

alert_id = alert_manager.save_alert(sample_alert)


# Step 2: Execute automated response
print("\nSTEP 2: Executing Incident Response")

if alert_id:

    response_engine.handle_alert(
        sample_alert,
        alert_id
    )


# Step 3: Retrieve response history
print("\nSTEP 3: Retrieving Response History")

if alert_id:

    history = get_response_history(alert_id)

    for record in history:

        print("\nAction:", record["action"])

        print("Target:", record["target"])

        print("Result:", record["result"])

        print("Message:", record["message"])


from alert_management.alert_manager import AlertManager


# Create AlertManager object
manager = AlertManager()


# Sample rule-based security alert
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


# 1. Save alert
print("\n1. Saving Security Alert")

alert_id = manager.save_alert(sample_alert)


# 2. Retrieve all alerts
print("\n2. Retrieving All Alerts")

alerts = manager.get_all_alerts()

for alert in alerts:

    print(alert)


# 3. Retrieve critical alerts
print("\n3. Retrieving Critical Alerts")

critical_alerts = manager.get_alerts_by_severity("CRITICAL")

for alert in critical_alerts:

    print(alert["alert_id"], alert["threat_name"])


# 4. Update alert status
print("\n4. Updating Alert Status")

if alert_id:

    manager.update_alert_status(
        alert_id,
        "INVESTIGATING"
    )


# 5. Generate threat statistics
print("\n5. Threat Statistics")

statistics = manager.get_threat_statistics()

print("\nSeverity Statistics:")

for item in statistics["severity"]:

    print(item["severity"], ":", item["total"])


print("\nStatus Statistics:")

for item in statistics["status"]:

    print(item["status"], ":", item["total"])

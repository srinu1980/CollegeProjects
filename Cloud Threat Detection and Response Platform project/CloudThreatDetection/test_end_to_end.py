
from detection.threat_analyzer import analyze_cloud_event

from alert_management.alert_manager import AlertManager

from response.response_engine import IncidentResponseEngine


# Initialize application modules
alert_manager = AlertManager()

response_engine = IncidentResponseEngine()


# Sample suspicious cloud event
test_event = {

    "timestamp": "2026-12-24T10:30:00",

    "user": "admin",

    "ip_address": "203.0.113.25",

    "event_type": "UNAUTHORIZED_ACCESS",

    "status": "FAILED",

    "resource": "IAM_SERVICE",

    "severity": "HIGH",

    # Features required by the ML detector
    "event_hour": 10,

    "is_failed": 1,

    "is_admin_user": 1,

    "is_sensitive_resource": 1,

    "is_private_ip": 0,

    "is_security_event": 1
}


print("\n========== END-TO-END TEST ==========")


# STEP 1: Threat detection
print("\nSTEP 1: Threat Detection")

alerts = analyze_cloud_event(test_event)

print("Detected alerts:", len(alerts))


# STEP 2: Save alerts
print("\nSTEP 2: Alert Management")

for alert in alerts:

    alert_id = alert_manager.save_alert(alert)

    if alert_id:

        # STEP 3: Automated response
        print("\nSTEP 3: Incident Response")

        response_engine.handle_alert(
            alert,
            alert_id
        )


# STEP 4: Display all alerts
print("\nSTEP 4: Database Verification")

all_alerts = alert_manager.get_all_alerts()

print("Total alerts in database:", len(all_alerts))


print("\n========== TEST COMPLETED ==========")


# ==================================================
# TEST RULE-BASED THREAT DETECTION
# ==================================================

from datetime import datetime, timezone, timedelta

from detection.rule_engine import ThreatDetectionEngine


# Initialize engine
engine = ThreatDetectionEngine()


# Generate test cloud event
def create_test_event(
    event_type,
    user="admin",
    ip="185.220.101.10",
    status="FAILED",
    seconds=0
):

    timestamp = (
        datetime.now(timezone.utc)
        + timedelta(seconds=seconds)
    ).isoformat()

    return {

        "timestamp": timestamp,

        "user": user,

        "ip_address": ip,

        "event_type": event_type,

        "status": status,

        "resource": "IAM_SERVICE",

        "severity": "HIGH"

    }


# ==================================================
# TEST 1: FAILED LOGIN
# ==================================================

print("\nTEST 1: Failed Login Detection")

event = create_test_event("FAILED_LOGIN")

alerts = engine.analyze_event(event)

for alert in alerts:

    print(alert["threat_name"], alert["severity"])


# ==================================================
# TEST 2: BRUTE FORCE ATTACK
# ==================================================

print("\nTEST 2: Brute Force Detection")

engine = ThreatDetectionEngine()

for i in range(5):

    event = create_test_event(
        "FAILED_LOGIN",
        seconds=i
    )

    alerts = engine.analyze_event(event)

    if alerts:

        for alert in alerts:

            if alert["rule_id"] == "R001":

                print("BRUTE FORCE DETECTED")

                print("Severity:", alert["severity"])


# ==================================================
# TEST 3: UNAUTHORIZED ACCESS
# ==================================================

print("\nTEST 3: Unauthorized Access")

engine = ThreatDetectionEngine()

event = create_test_event(
    "UNAUTHORIZED_ACCESS"
)

alerts = engine.analyze_event(event)

for alert in alerts:

    print(alert["threat_name"], alert["severity"])


# ==================================================
# TEST 4: PRIVILEGE ESCALATION
# ==================================================

print("\nTEST 4: Privilege Escalation")

engine = ThreatDetectionEngine()

event = create_test_event(
    "PRIVILEGE_ESCALATION"
)

alerts = engine.analyze_event(event)

for alert in alerts:

    print(alert["threat_name"], alert["severity"])


# ==================================================
# TEST 5: SUSPICIOUS DOWNLOAD
# ==================================================

print("\nTEST 5: Suspicious Download")

engine = ThreatDetectionEngine()

event = create_test_event(
    "SUSPICIOUS_DOWNLOAD"
)

alerts = engine.analyze_event(event)

for alert in alerts:

    print(alert["threat_name"], alert["severity"])


# ==================================================
# TEST 6: API ABUSE
# ==================================================

print("\nTEST 6: API Abuse")

engine = ThreatDetectionEngine()

event = create_test_event(
    "API_ABUSE",
    status="FAILED"
)

alerts = engine.analyze_event(event)

for alert in alerts:

    print(alert["threat_name"], alert["severity"])


print("\nAll detection tests completed.")

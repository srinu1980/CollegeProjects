
# =====================================================
# COMBINED CLOUD THREAT ANALYZER
# RULE-BASED + MACHINE LEARNING
# =====================================================

from detection.rule_engine import ThreatDetectionEngine

from detection.ml_detector import detect_anomaly


# Initialize rule engine
detection_engine = ThreatDetectionEngine()


# =====================================================
# STEP 1: ANALYZE CLOUD EVENT
# =====================================================

def analyze_cloud_event(event):

    # Store all detected alerts
    alerts = []

    # -----------------------------------------------
    # Rule-Based Detection
    # -----------------------------------------------

    rule_alerts = detection_engine.analyze_event(event)

    alerts.extend(rule_alerts)

    # -----------------------------------------------
    # Machine Learning Detection
    # -----------------------------------------------

    ml_result = detect_anomaly(event)

    # Check ML prediction
    if ml_result["prediction"] == "ANOMALOUS":

        ml_alert = {

            "alert_id": "ALERT-ML001",

            "rule_id": "ML001",

            "threat_name": "Machine Learning Anomaly",

            "description": (
                "Unusual cloud activity detected by "
                "Isolation Forest."
            ),

            "severity": "MEDIUM",

            "user": event["user"],

            "ip_address": event["ip_address"],

            "resource": event["resource"],

            "event_type": event["event_type"],

            "timestamp": event["timestamp"],

            "prediction": ml_result["prediction"],

            "anomaly_score": ml_result["anomaly_score"],

            "status": "OPEN"

        }

        alerts.append(ml_alert)

    return alerts


# =====================================================
# STEP 2: DISPLAY DETECTED THREATS
# =====================================================

def display_threats(alerts):

    if not alerts:

        print("\nNo threat detected.")

        return

    print("\nSECURITY THREATS DETECTED")

    print("=" * 60)

    for alert in alerts:

        print("Alert ID   :", alert["alert_id"])

        print("Rule ID    :", alert["rule_id"])

        print("Threat     :", alert["threat_name"])

        print("Severity   :", alert["severity"])

        print("User       :", alert["user"])

        print("IP Address :", alert["ip_address"])

        print("Description:", alert["description"])

        if "anomaly_score" in alert:

            print(
                "Anomaly Score:",
                alert["anomaly_score"]
            )

        print("-" * 60)

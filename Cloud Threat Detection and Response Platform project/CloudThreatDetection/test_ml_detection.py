
# =====================================================
# TEST MACHINE LEARNING CLOUD THREAT DETECTION
# =====================================================

from detection.ml_detector import detect_anomaly


# -----------------------------------------------
# TEST 1: NORMAL CLOUD ACTIVITY
# -----------------------------------------------

normal_event = {

    "event_hour": 14,

    "is_failed": 0,

    "is_admin_user": 0,

    "is_sensitive_resource": 0,

    "is_private_ip": 1,

    "is_security_event": 0

}


print("\nTEST 1: NORMAL CLOUD ACTIVITY")

normal_result = detect_anomaly(normal_event)

print("Prediction:", normal_result["prediction"])

print("Anomaly Score:", normal_result["anomaly_score"])


# -----------------------------------------------
# TEST 2: SUSPICIOUS CLOUD ACTIVITY
# -----------------------------------------------

suspicious_event = {

    "event_hour": 2,

    "is_failed": 1,

    "is_admin_user": 1,

    "is_sensitive_resource": 1,

    "is_private_ip": 0,

    "is_security_event": 1

}


print("\nTEST 2: SUSPICIOUS CLOUD ACTIVITY")

suspicious_result = detect_anomaly(suspicious_event)

print("Prediction:", suspicious_result["prediction"])

print("Anomaly Score:", suspicious_result["anomaly_score"])


# -----------------------------------------------
# TEST 3: VALIDATE PREDICTIONS
# -----------------------------------------------

assert normal_result["prediction"] in [
    "NORMAL",
    "ANOMALOUS"
]

assert suspicious_result["prediction"] in [
    "NORMAL",
    "ANOMALOUS"
]

print("\nML Prediction Tests Completed.")

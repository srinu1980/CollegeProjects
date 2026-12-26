
# =====================================================
# MACHINE LEARNING CLOUD THREAT DETECTOR
# =====================================================

import joblib
import pandas as pd

from pathlib import Path


# =====================================================
# STEP 1: DEFINE MODEL PATH
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_FILE = BASE_DIR / "models" / "isolation_forest.pkl"


# =====================================================
# STEP 2: DEFINE FEATURES
# =====================================================

FEATURES = [

    "event_hour",

    "is_failed",

    "is_admin_user",

    "is_sensitive_resource",

    "is_private_ip",

    "is_security_event"

]


# =====================================================
# STEP 3: LOAD TRAINED MODEL
# =====================================================

def load_model():

    if not MODEL_FILE.exists():

        raise FileNotFoundError(
            "ML model not found. Run train_model.py first."
        )

    # Load trusted locally trained model
    model = joblib.load(MODEL_FILE)

    return model


# Load model once when module is imported
ml_model = load_model()


# =====================================================
# STEP 4: EXTRACT FEATURES
# =====================================================

def extract_features(event):

    feature_data = {

        "event_hour": event["event_hour"],

        "is_failed": event["is_failed"],

        "is_admin_user": event["is_admin_user"],

        "is_sensitive_resource": event["is_sensitive_resource"],

        "is_private_ip": event["is_private_ip"],

        "is_security_event": event["is_security_event"]

    }

    # Convert features into DataFrame
    feature_df = pd.DataFrame(
        [feature_data],
        columns=FEATURES
    )

    return feature_df


# =====================================================
# STEP 5: DETECT ANOMALIES
# =====================================================

def detect_anomaly(event):

    # Extract numerical features
    features = extract_features(event)

    # Predict event
    prediction = ml_model.predict(features)[0]

    # Get anomaly score
    # Higher score means more anomalous
    anomaly_score = -float(
        ml_model.decision_function(features)[0]
    )

    # Convert prediction
    if prediction == -1:

        result = "ANOMALOUS"

    else:

        result = "NORMAL"

    # Return ML result
    ml_result = {

        "prediction": result,

        "prediction_code": int(prediction),

        "anomaly_score": round(anomaly_score, 4)

    }

    return ml_result


# =====================================================
# STEP 6: TEST DETECTOR
# =====================================================

if __name__ == "__main__":

    sample_event = {

        "event_hour": 2,

        "is_failed": 1,

        "is_admin_user": 1,

        "is_sensitive_resource": 1,

        "is_private_ip": 0,

        "is_security_event": 1

    }

    result = detect_anomaly(sample_event)

    print("\nMachine Learning Prediction")

    print("---------------------------")

    print("Prediction:", result["prediction"])

    print("Prediction Code:", result["prediction_code"])

    print("Anomaly Score:", result["anomaly_score"])

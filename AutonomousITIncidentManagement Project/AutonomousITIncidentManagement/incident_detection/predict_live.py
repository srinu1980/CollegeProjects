
# incident_detection/predict_live.py

import joblib
import pandas as pd


# Load the trained Isolation Forest model.
MODEL_PATH = "models/anomaly_model.pkl"

# Keep the same feature order used during training.
FEATURE_COLUMNS = [
    "CPU",
    "Memory",
    "Disk",
    "Network_Sent_Rate_MBps",
    "Network_Received_Rate_MBps"
]


def predict_live_anomaly(metrics):

    """
    Predict whether live system metrics are normal or anomalous.
    """

    # Load the trained ML model.
    model = joblib.load(MODEL_PATH)

    # Convert live metrics into the expected DataFrame format.
    input_data = pd.DataFrame(
        [[
            metrics["cpu"],
            metrics["memory"],
            metrics["disk"],
            metrics["network_sent_rate"],
            metrics["network_received_rate"]
        ]],
        columns=FEATURE_COLUMNS
    )

    # Isolation Forest:
    # 1 = Normal
    # -1 = Anomaly
    prediction = model.predict(input_data)[0]

    # Obtain anomaly decision score.
    score = model.decision_function(input_data)[0]

    if prediction == -1:
        result = "Anomaly"
    else:
        result = "Normal"

    return {
        "prediction": result,
        "anomaly_score": float(score)
    }

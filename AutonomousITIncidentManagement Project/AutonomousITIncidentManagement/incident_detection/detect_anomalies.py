
import pandas as pd
import numpy as np
import joblib
import os
import matplotlib.pyplot as plt

from sklearn.metrics import classification_report, confusion_matrix


# ---------------------------------------------
# 1. Configuration
# ---------------------------------------------

MODEL_FILE = "models/anomaly_model.pkl"

TEST_FILE = "dataset/test_metrics.csv"

ALERT_FILE = "reports/incident_alerts.csv"

GRAPH_FILE = "reports/anomaly_detection.png"

FEATURES = [
    "CPU",
    "Memory",
    "Disk",
    "Network_Sent_Rate_MBps",
    "Network_Received_Rate_MBps"
]


# ---------------------------------------------
# 2. Load trained ML model
# ---------------------------------------------

def load_model():

    print("\nLoading trained ML model...")

    model = joblib.load(MODEL_FILE)

    print("Model loaded successfully!")

    return model


# ---------------------------------------------
# 3. Load testing data
# ---------------------------------------------

def load_test_data():

    print("\nLoading test monitoring data...")

    df = pd.read_csv(TEST_FILE)

    print("Total records:", len(df))

    return df


# ---------------------------------------------
# 4. Detect anomalies
# ---------------------------------------------

def detect_anomalies(model, df):

    print("\nRunning anomaly detection...")

    # Select required ML features
    X = df[FEATURES]

    # Predict observations
    predictions = model.predict(X)

    # Convert ML predictions into readable labels
    df["Prediction"] = np.where(
        predictions == -1,
        "Anomaly",
        "Normal"
    )

    # Calculate anomaly scores
    df["Anomaly_Score"] = model.decision_function(X)

    print("\nDetection completed!")

    return df


# ---------------------------------------------
# 5. Display detection results
# ---------------------------------------------

def display_results(df):

    print("\n====================================")

    print(" ANOMALY DETECTION RESULTS ")

    print("====================================")

    print("\nPrediction Summary:")

    print(df["Prediction"].value_counts())

    print("\nDetected Anomalies:")

    anomalies = df[df["Prediction"] == "Anomaly"]

    print(
        anomalies[
            FEATURES + ["Prediction", "Anomaly_Score"]
        ].to_string(index=False)
    )


# ---------------------------------------------
# 6. Generate incident alerts
# ---------------------------------------------

def generate_alerts(df):

    # Select detected anomalies
    anomalies = df[
        df["Prediction"] == "Anomaly"
    ].copy()

    # Assign incident identifiers
    anomalies.insert(
        0,
        "Incident_ID",
        ["INC-" + str(i + 1) for i in range(len(anomalies))]
    )

    # Add incident description
    anomalies["Incident_Description"] = (
        "Unusual server performance detected"
    )

    # Save incident alerts
    os.makedirs("reports", exist_ok=True)

    anomalies.to_csv(
        ALERT_FILE,
        index=False
    )

    print("\nIncident alerts generated:", len(anomalies))

    print("Alert file:", ALERT_FILE)


# ---------------------------------------------
# 7. Evaluate model using test labels
# ---------------------------------------------

def evaluate_model(df):

    if "Actual_Label" not in df.columns:

        print("\nActual labels unavailable.")

        return

    print("\n====================================")

    print(" MODEL EVALUATION ")

    print("====================================")

    print(
        classification_report(
            df["Actual_Label"],
            df["Prediction"],
            labels=["Normal", "Anomaly"],
            zero_division=0
        )
    )

    print("Confusion Matrix:")

    print(
        confusion_matrix(
            df["Actual_Label"],
            df["Prediction"],
            labels=["Normal", "Anomaly"]
        )
    )


# ---------------------------------------------
# 8. Generate anomaly visualization
# ---------------------------------------------

def generate_graph(df):

    plt.figure(figsize=(9, 6))

    normal = df[df["Prediction"] == "Normal"]

    anomalies = df[df["Prediction"] == "Anomaly"]

    plt.scatter(
        normal["CPU"],
        normal["Memory"],
        label="Normal"
    )

    plt.scatter(
        anomalies["CPU"],
        anomalies["Memory"],
        label="Detected Anomaly"
    )

    plt.xlabel("CPU Utilization (%)")

    plt.ylabel("Memory Utilization (%)")

    plt.title("Server Anomaly Detection")

    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(GRAPH_FILE)

    plt.close()

    print("\nAnomaly graph saved:", GRAPH_FILE)


# ---------------------------------------------
# 9. Main execution
# ---------------------------------------------

def main():

    os.makedirs("reports", exist_ok=True)

    model = load_model()

    df = load_test_data()

    df = detect_anomalies(model, df)

    display_results(df)

    generate_alerts(df)

    evaluate_model(df)

    generate_graph(df)

    print("\nAnomaly detection completed!")


if __name__ == "__main__":

    main()

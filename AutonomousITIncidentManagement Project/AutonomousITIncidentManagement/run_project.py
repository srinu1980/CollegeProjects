
# run_project.py

import os
import csv
import time

from datetime import datetime

# Import real-time monitoring.
from data_collection.live_monitor import collect_system_metrics

# Import ML anomaly prediction.
from incident_detection.predict_live import predict_live_anomaly

# Import LangGraph application.
from ai_agents.incident_graph import incident_app


# Configuration.
CONTINUOUS_MONITORING = False

MONITOR_INTERVAL = 10

LIVE_HISTORY_FILE = "reports/live_metrics_history.csv"


def save_live_metrics(incident_id, metrics, phase):

    """
    Save actual observed system metrics.
    """

    os.makedirs("reports", exist_ok=True)

    file_exists = os.path.isfile(LIVE_HISTORY_FILE)

    with open(
        LIVE_HISTORY_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:

            writer.writerow([
                "Incident_ID",
                "Timestamp",
                "Phase",
                "CPU",
                "Memory",
                "Disk",
                "Network_Sent_MBps",
                "Network_Received_MBps"
            ])

        writer.writerow([
            incident_id,
            metrics["timestamp"],
            phase,
            metrics["cpu"],
            metrics["memory"],
            metrics["disk"],
            metrics["network_sent_rate"],
            metrics["network_received_rate"]
        ])


def process_monitoring_cycle():

    """
    Execute one complete monitoring cycle.
    """

    print("\n========================================")
    print("AUTONOMOUS IT INCIDENT MANAGEMENT")
    print("========================================")

    # Step 1: Collect actual system metrics.
    metrics = collect_system_metrics()

    print("\nSTEP 1: LIVE SYSTEM MONITORING")

    print("CPU:", metrics["cpu"], "%")
    print("Memory:", metrics["memory"], "%")
    print("Disk:", metrics["disk"], "%")

    print(
        "Network Sent:",
        metrics["network_sent_rate"],
        "MB/s"
    )

    print(
        "Network Received:",
        metrics["network_received_rate"],
        "MB/s"
    )

    # Generate a unique incident identifier for this cycle.
    incident_id = (
        "INC-" + datetime.now().strftime("%Y%m%d%H%M%S")
    )

    # Save actual observed metrics.
    save_live_metrics(
        incident_id,
        metrics,
        "BEFORE"
    )

    # Step 2: Run ML anomaly detection.
    print("\nSTEP 2: ML ANOMALY DETECTION")

    prediction_result = predict_live_anomaly(metrics)

    ml_prediction = prediction_result["prediction"]

    print("Prediction:", ml_prediction)

    print(
        "Anomaly Score:",
        prediction_result["anomaly_score"]
    )

    # Stop if the system is classified as normal.
    if ml_prediction == "Normal":

        print("\nSystem classified as normal.")

        print("No incident workflow required.")

        return

    # Step 3: Human approval.
    print("\nSTEP 3: HUMAN APPROVAL")

    approval_input = input(
        "Approve simulated remediation? (yes/no): "
    )

    approved = (
        approval_input.strip().lower() == "yes"
    )

    # Step 4: Prepare LangGraph input.
    incident = {

        "incident_id": incident_id,

        "cpu": metrics["cpu"],

        "memory": metrics["memory"],

        "disk": metrics["disk"],

        "ml_prediction": ml_prediction,

        "approved": approved
    }

    # Step 5: Execute the Agentic AI workflow.
    print("\nSTEP 4: EXECUTING LANGGRAPH WORKFLOW")

    result = incident_app.invoke(incident)

    print("\nFINAL INCIDENT REPORT:")

    print(
        result.get(
            "final_report",
            "No incident report generated."
        )
    )

    # Step 6: Collect actual metrics again.
    # The remediation in this project is simulated.
    print("\nSTEP 5: POST-WORKFLOW LIVE OBSERVATION")

    after_metrics = collect_system_metrics()

    save_live_metrics(
        incident_id,
        after_metrics,
        "AFTER"
    )

    print("Actual CPU:", after_metrics["cpu"], "%")
    print("Actual Memory:", after_metrics["memory"], "%")
    print("Actual Disk:", after_metrics["disk"], "%")

    print(
        "\nNote: These are actual observed metrics. "
        "The remediation itself was simulated."
    )

    print("\nMonitoring cycle completed.")


def main():

    print("Starting Autonomous IT Incident Management...")

    try:

        while True:

            process_monitoring_cycle()

            if not CONTINUOUS_MONITORING:
                break

            print(
                f"\nNext monitoring cycle in "
                f"{MONITOR_INTERVAL} seconds..."
            )

            time.sleep(MONITOR_INTERVAL)

    except KeyboardInterrupt:

        print("\nMonitoring stopped by user.")

    print("\nApplication terminated.")


if __name__ == "__main__":

    main()

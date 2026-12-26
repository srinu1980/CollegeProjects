
# ==================================================
# REAL-TIME CLOUD THREAT DETECTION PLATFORM
# PART 4 - COMPLETE INTEGRATION
# ==================================================
from alert_management.alert_manager import AlertManager
import json
import time
from detection.threat_analyzer import (
    analyze_cloud_event,
    display_threats
)
import traceback
from alert_management.alert_manager import AlertManager

from response.response_engine import IncidentResponseEngine
from pathlib import Path

from data_collection.log_collector import collect_new_events

from preprocessing.log_processor import (
    process_event,
    display_processed_event
)

from detection.threat_analyzer import (
    analyze_cloud_event,
    display_threats
)


# Project directory
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

PROCESSED_FILE = DATA_DIR / "processed_logs.json"

ALERT_FILE = DATA_DIR / "detected_threats.json"

def start_monitoring():

    print("\n======================================")
    print(" CLOUD THREAT DETECTION SYSTEM")
    print(" REAL-TIME MONITORING STARTED")
    print("======================================")

    try:

        while True:

            # Collect new cloud events
            new_events = collect_new_events()

            for event in new_events:

                # Use the existing Part 3 processor
                processed_event = process_event(event)

                if processed_event:

                    # Run the complete security workflow
                    process_security_event(processed_event)

            # Wait before checking for new events
            time.sleep(2)

    except KeyboardInterrupt:

        print("\nMonitoring stopped by user.")

    except Exception as error:

        print("Monitoring error:", error)

        traceback.print_exc()


if __name__ == "__main__":

    start_monitoring()
# ==================================================
# SAVE PROCESSED EVENT
# ==================================================

def save_processed_event(event):

    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    logs = []

    if PROCESSED_FILE.exists():

        try:

            with open(PROCESSED_FILE, "r") as file:

                logs = json.load(file)

        except json.JSONDecodeError:

            logs = []

    logs.append(event)

    with open(PROCESSED_FILE, "w") as file:

        json.dump(logs, file, indent=4)


# ==================================================
# SAVE SECURITY ALERT
# ==================================================

def save_alert(alert):

    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    alerts = []

    if ALERT_FILE.exists():

        try:

            with open(ALERT_FILE, "r") as file:

                alerts = json.load(file)

        except json.JSONDecodeError:

            alerts = []

    alerts.append(alert)

    with open(ALERT_FILE, "w") as file:

        json.dump(alerts, file, indent=4)


def process_security_event(processed_event):
    """
    Complete security processing workflow:

    1. Detect threats using Rule Engine and ML.
    2. Save alerts into SQLite.
    3. Execute simulated incident response.
    4. Display detected alerts.
    """

    print("\n------------------------------------")
    print("PROCESSING CLOUD SECURITY EVENT")
    print("------------------------------------")

    try:

        # Step 1: Detect threats
        alerts = analyze_cloud_event(processed_event)

        # Step 2: Check whether threats were detected
        if not alerts:

            print("No security threats detected.")

            return

        print("Total alerts detected:", len(alerts))

        # Step 3: Save each alert and execute response
        for alert in alerts:

            # Save alert into SQLite
            alert_id = alert_manager.save_alert(alert)

            if alert_id:

                # Execute simulated incident response
                response_engine.handle_alert(
                    alert,
                    alert_id
                )

            else:

                print("Alert storage failed. Response skipped.")

        # Step 4: Display alerts
        display_threats(alerts)

    except Exception as error:

        print("Error processing security event:", error)

        traceback.print_exc()

# ==================================================
# MAIN APPLICATION
# ==================================================

def start_application():

    print("=" * 60)

    print("REAL-TIME CLOUD THREAT DETECTION PLATFORM")

    print("PART 4 - RULE-BASED THREAT DETECTION")

    print("=" * 60)

    try:

        for event in collect_new_events():

            # STEP 1: Process cloud event
            processed_event = process_event(event)

            if processed_event is None:

                print("Invalid event discarded.")

                continue

            # STEP 2: Display processed event
            display_processed_event(processed_event)

            # STEP 3: Save processed event
            save_processed_event(processed_event)

            # STEP 4: Analyze cloud event
            alerts = analyze_cloud_event(
                processed_event
            )

            # STEP 5: Display detected threats
            display_threats(alerts)

            # STEP 6: Save alerts
            for alert in alerts:

                save_alert(alert)

    except KeyboardInterrupt:

        print("\nCloud Threat Detection Stopped.")



# ==================================================
# EXECUTION
# ==================================================

if __name__ == "__main__":

    start_application()

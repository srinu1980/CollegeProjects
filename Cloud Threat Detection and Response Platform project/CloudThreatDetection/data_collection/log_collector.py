
# -----------------------------------------------
# REAL-TIME CLOUD LOG COLLECTOR
# -----------------------------------------------

import json
import time

from pathlib import Path


# -----------------------------------------------
# STEP 1: Define project directory
# -----------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_FILE = BASE_DIR / "data" / "cloud_logs.json"


# -----------------------------------------------
# STEP 2: Read cloud logs from JSON file
# -----------------------------------------------

def read_cloud_logs():

    if not LOG_FILE.exists():

        return []

    try:

        with open(LOG_FILE, "r", encoding="utf-8") as file:

            logs = json.load(file)

        # Verify JSON structure
        if not isinstance(logs, list):

            print("Invalid cloud log format.")

            return []

        return logs

    except json.JSONDecodeError:

        # File may be temporarily incomplete
        # while the generator is writing new data
        return []

    except OSError as error:

        print("Log reading error:", error)

        return []


# -----------------------------------------------
# STEP 3: Collect only newly generated events
# -----------------------------------------------

def collect_new_events(poll_interval=2):

    print("\nReal-Time Cloud Log Collector Started")

    print("Monitoring:", LOG_FILE)

    print("Press CTRL+C to stop monitoring.")

    processed_count = 0

    try:

        while True:

            # Read current cloud activity logs
            logs = read_cloud_logs()

            # Handle file reset or replacement
            if len(logs) < processed_count:

                processed_count = 0

            # Identify newly added events
            new_events = logs[processed_count:]

            # Process newly discovered events
            for event in new_events:

                yield event

            # Update processed event count
            processed_count = len(logs)

            # Wait before next monitoring cycle
            time.sleep(poll_interval)

    except KeyboardInterrupt:

        print("\nCloud log monitoring stopped.")


# -----------------------------------------------
# STEP 4: Test collector independently
# -----------------------------------------------

if __name__ == "__main__":

    try:

        for event in collect_new_events():

            print("\nNew Cloud Event Collected")

            print(json.dumps(event, indent=4))

    except KeyboardInterrupt:

        print("\nCollector stopped.")

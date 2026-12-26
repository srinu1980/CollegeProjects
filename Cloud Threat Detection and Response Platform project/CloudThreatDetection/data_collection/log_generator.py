
# Import required Python modules

import json
import random
import time

from datetime import datetime, timezone
from pathlib import Path


# Import project configuration
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from config import LOG_FILE


# -------------------------------------------------
# STEP 1: Define sample cloud users
# -------------------------------------------------

USERS = [
    "admin",
    "john",
    "smith",
    "alice",
    "developer",
    "guest"
]


# -------------------------------------------------
# STEP 2: Define sample IP addresses
# -------------------------------------------------

NORMAL_IPS = [
    "192.168.1.100",
    "192.168.1.101",
    "192.168.1.102",
    "10.0.0.15"
]

SUSPICIOUS_IPS = [
    "185.220.101.10",
    "45.155.205.20",
    "103.75.118.25",
    "198.51.100.50"
]


# -------------------------------------------------
# STEP 3: Define cloud resources
# -------------------------------------------------

RESOURCES = [
    "AWS_CONSOLE",
    "EC2_INSTANCE",
    "S3_BUCKET",
    "RDS_DATABASE",
    "IAM_SERVICE",
    "LAMBDA_FUNCTION"
]


# -------------------------------------------------
# STEP 4: Generate a timestamp
# -------------------------------------------------

def generate_timestamp():

    # Generate current UTC timestamp
    return datetime.now(timezone.utc).isoformat()


# -------------------------------------------------
# STEP 5: Generate normal cloud activity
# -------------------------------------------------

def generate_normal_event():

    event = {

        "timestamp": generate_timestamp(),

        "user": random.choice(USERS),

        "ip_address": random.choice(NORMAL_IPS),

        "event_type": random.choice([
            "LOGIN",
            "API_ACCESS",
            "DATA_ACCESS"
        ]),

        "status": "SUCCESS",

        "resource": random.choice(RESOURCES),

        "severity": "LOW"

    }

    return event


# -------------------------------------------------
# STEP 6: Generate suspicious cloud activity
# -------------------------------------------------

def generate_suspicious_event():

    attack_type = random.choice([

        "FAILED_LOGIN",

        "UNAUTHORIZED_ACCESS",

        "API_ABUSE",

        "PRIVILEGE_ESCALATION",

        "SUSPICIOUS_DOWNLOAD"

    ])

    event = {

        "timestamp": generate_timestamp(),

        "user": random.choice(USERS),

        "ip_address": random.choice(SUSPICIOUS_IPS),

        "event_type": attack_type,

        "status": "FAILED",

        "resource": random.choice(RESOURCES),

        "severity": random.choice([
            "MEDIUM",
            "HIGH",
            "CRITICAL"
        ])

    }

    return event


# -------------------------------------------------
# STEP 7: Generate cloud activity
# -------------------------------------------------

def generate_cloud_event():

    # Generate 70% normal and 30% suspicious events
    probability = random.random()

    if probability < 0.70:

        return generate_normal_event()

    else:

        return generate_suspicious_event()


# -------------------------------------------------
# STEP 8: Save event into JSON file
# -------------------------------------------------

def save_event(event):

    # Create data directory if it does not exist
    log_path = Path(LOG_FILE)

    log_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Load existing logs
    if log_path.exists():

        try:

            with open(log_path, "r", encoding="utf-8") as file:

                logs = json.load(file)

        except json.JSONDecodeError:

            logs = []

    else:

        logs = []

    # Add new event
    logs.append(event)

    # Write updated logs into JSON file
    with open(log_path, "w", encoding="utf-8") as file:

        json.dump(
            logs,
            file,
            indent=4
        )


# -------------------------------------------------
# STEP 9: Display generated event
# -------------------------------------------------

def display_event(event):

    print("\nNew Cloud Activity Detected")

    print("-" * 50)

    print("Timestamp :", event["timestamp"])

    print("User      :", event["user"])

    print("IP Address:", event["ip_address"])

    print("Event Type:", event["event_type"])

    print("Status    :", event["status"])

    print("Resource  :", event["resource"])

    print("Severity  :", event["severity"])

    print("-" * 50)


# -------------------------------------------------
# STEP 10: Continuously generate cloud activities
# -------------------------------------------------

def start_log_generation():

    print("\nCloud Activity Log Generator Started")

    print("Press CTRL+C to stop generation.")

    try:

        while True:

            # Generate a new cloud event
            event = generate_cloud_event()

            # Save event into JSON file
            save_event(event)

            # Display event
            display_event(event)

            # Wait for next event
            time.sleep(3)

    except KeyboardInterrupt:

        print("\nLog generation stopped by user.")


# -------------------------------------------------
# Main execution
# -------------------------------------------------

if __name__ == "__main__":

    start_log_generation()

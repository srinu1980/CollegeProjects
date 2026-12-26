
# -----------------------------------------------
# CLOUD LOG PROCESSOR
# -----------------------------------------------

import ipaddress

from datetime import datetime


# -----------------------------------------------
# STEP 1: Define allowed event types
# -----------------------------------------------

ALLOWED_EVENTS = [

    "LOGIN",
    "API_ACCESS",
    "DATA_ACCESS",
    "FAILED_LOGIN",
    "UNAUTHORIZED_ACCESS",
    "API_ABUSE",
    "PRIVILEGE_ESCALATION",
    "SUSPICIOUS_DOWNLOAD"

]


# -----------------------------------------------
# STEP 2: Validate IP address
# -----------------------------------------------

def validate_ip(ip_address):

    try:

        # Check whether IP is valid
        ip = ipaddress.ip_address(ip_address)

        return True

    except ValueError:

        return False


# -----------------------------------------------
# STEP 3: Validate timestamp
# -----------------------------------------------

def validate_timestamp(timestamp):

    try:

        datetime.fromisoformat(
            timestamp.replace("Z", "+00:00")
        )

        return True

    except (ValueError, TypeError, AttributeError):

        return False


# -----------------------------------------------
# STEP 4: Process individual cloud event
# -----------------------------------------------

def process_event(event):

    # Check whether input is a dictionary
    if not isinstance(event, dict):

        return None

    # Required fields
    required_fields = [

        "timestamp",
        "user",
        "ip_address",
        "event_type",
        "status",
        "resource",
        "severity"

    ]

    # Validate required fields
    for field in required_fields:

        if field not in event:

            return None

        if not isinstance(event[field], str):

            return None

        if not event[field].strip():

            return None

    # Normalize values
    timestamp = event["timestamp"].strip()

    user = event["user"].strip().lower()

    ip_address = event["ip_address"].strip()

    event_type = event["event_type"].strip().upper()

    status = event["status"].strip().upper()

    resource = event["resource"].strip().upper()

    severity = event["severity"].strip().upper()

    # -------------------------------------------
    # Validate timestamp
    # -------------------------------------------

    if not validate_timestamp(timestamp):

        print("Invalid timestamp:", timestamp)

        return None

    # -------------------------------------------
    # Validate IP address
    # -------------------------------------------

    if not validate_ip(ip_address):

        print("Invalid IP address:", ip_address)

        return None

    ip = ipaddress.ip_address(ip_address)

    # -------------------------------------------
    # Validate event type
    # -------------------------------------------

    if event_type not in ALLOWED_EVENTS:

        print("Unknown event type:", event_type)

        return None

    # -------------------------------------------
    # Validate status
    # -------------------------------------------

    if status not in ["SUCCESS", "FAILED"]:

        print("Invalid event status:", status)

        return None

    # -------------------------------------------
    # Validate severity
    # -------------------------------------------

    if severity not in [
        "LOW",
        "MEDIUM",
        "HIGH",
        "CRITICAL"
    ]:

        print("Invalid severity:", severity)

        return None

    # -------------------------------------------
    # STEP 5: Feature extraction
    # -------------------------------------------

    event_datetime = datetime.fromisoformat(
        timestamp.replace("Z", "+00:00")
    )

    # Extract hour from timestamp
    event_hour = event_datetime.hour

    # Identify failed activity
    is_failed = 1 if status == "FAILED" else 0

    # Identify privileged user
    is_admin_user = 1 if user == "admin" else 0

    # Identify sensitive resource
    sensitive_resources = [
        "IAM_SERVICE",
        "RDS_DATABASE",
        "S3_BUCKET"
    ]

    is_sensitive_resource = (
        1 if resource in sensitive_resources else 0
    )

    # Identify private IP
    is_private_ip = 1 if ip.is_private else 0

    # Identify sensitive security event
    suspicious_event_types = [
        "FAILED_LOGIN",
        "UNAUTHORIZED_ACCESS",
        "API_ABUSE",
        "PRIVILEGE_ESCALATION",
        "SUSPICIOUS_DOWNLOAD"
    ]

    is_security_event = (
        1 if event_type in suspicious_event_types else 0
    )

    # -------------------------------------------
    # STEP 6: Create processed event
    # -------------------------------------------

    processed_event = {

        "timestamp": timestamp,

        "user": user,

        "ip_address": ip_address,

        "event_type": event_type,

        "status": status,

        "resource": resource,

        "severity": severity,

        # Extracted machine learning features

        "event_hour": event_hour,

        "is_failed": is_failed,

        "is_admin_user": is_admin_user,

        "is_sensitive_resource": is_sensitive_resource,

        "is_private_ip": is_private_ip,

        "is_security_event": is_security_event

    }

    return processed_event


# -----------------------------------------------
# STEP 7: Display processed event
# -----------------------------------------------

def display_processed_event(event):

    print("\nProcessed Cloud Event")

    print("-" * 50)

    for key, value in event.items():

        print(f"{key:30}: {value}")

    print("-" * 50)

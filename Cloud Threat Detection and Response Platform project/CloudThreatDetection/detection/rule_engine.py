
# ==================================================
# REAL-TIME CLOUD THREAT DETECTION ENGINE
# Part 4 - Rule-Based Detection
# ==================================================

from collections import deque
from datetime import datetime, timezone, timedelta


# ==================================================
# STEP 1: CONFIGURE SECURITY RULES
# ==================================================

FAILED_LOGIN_THRESHOLD = 5

API_REQUEST_THRESHOLD = 10

TIME_WINDOW_SECONDS = 60


# ==================================================
# STEP 2: THREAT DETECTION ENGINE CLASS
# ==================================================

class ThreatDetectionEngine:

    def __init__(self):

        # Store recent cloud activity events
        self.event_history = deque()

        print("Threat Detection Engine Initialized")


    # ==================================================
    # STEP 3: CONVERT TIMESTAMP
    # ==================================================

    def parse_timestamp(self, timestamp):

        event_time = datetime.fromisoformat(
            timestamp.replace("Z", "+00:00")
        )

        # Normalize timezone
        if event_time.tzinfo is None:

            event_time = event_time.replace(
                tzinfo=timezone.utc
            )

        return event_time


    # ==================================================
    # STEP 4: CREATE SECURITY ALERT
    # ==================================================

    def create_alert(
        self,
        rule_id,
        threat_name,
        description,
        severity,
        event
    ):

        alert = {

            "alert_id": f"ALERT-{rule_id}",

            "rule_id": rule_id,

            "threat_name": threat_name,

            "description": description,

            "severity": severity,

            "user": event["user"],

            "ip_address": event["ip_address"],

            "resource": event["resource"],

            "event_type": event["event_type"],

            "timestamp": event["timestamp"],

            "status": "OPEN"

        }

        return alert


    # ==================================================
    # STEP 5: REMOVE OLD EVENTS
    # ==================================================

    def clean_old_events(self, current_time):

        cutoff_time = current_time - timedelta(
            seconds=TIME_WINDOW_SECONDS
        )

        while self.event_history:

            oldest_event = self.event_history[0]

            oldest_time = self.parse_timestamp(
                oldest_event["timestamp"]
            )

            if oldest_time < cutoff_time:

                self.event_history.popleft()

            else:

                break


    # ==================================================
    # STEP 6: RULE R001 - BRUTE FORCE DETECTION
    # ==================================================

    def detect_brute_force(self, event, current_time):

        # Identify failed login attempts
        failed_attempts = [

            item for item in self.event_history

            if item["event_type"] == "FAILED_LOGIN"

            and item["user"] == event["user"]

            and item["ip_address"] == event["ip_address"]

        ]

        if len(failed_attempts) >= FAILED_LOGIN_THRESHOLD:

            return self.create_alert(

                "R001",

                "Brute Force Attack",

                f"Repeated failed login attempts detected. "
                f"Count: {len(failed_attempts)}",

                "CRITICAL",

                event

            )

        return None


    # ==================================================
    # STEP 7: RULE R002 - UNAUTHORIZED ACCESS
    # ==================================================

    def detect_unauthorized_access(self, event):

        if event["event_type"] == "UNAUTHORIZED_ACCESS":

            return self.create_alert(

                "R002",

                "Unauthorized Access",

                "Unauthorized cloud resource access detected.",

                "HIGH",

                event

            )

        return None


    # ==================================================
    # STEP 8: RULE R003 - PRIVILEGE ESCALATION
    # ==================================================

    def detect_privilege_escalation(self, event):

        if event["event_type"] == "PRIVILEGE_ESCALATION":

            return self.create_alert(

                "R003",

                "Privilege Escalation",

                "Suspicious privilege escalation activity detected.",

                "CRITICAL",

                event

            )

        return None


    # ==================================================
    # STEP 9: RULE R004 - API ABUSE
    # ==================================================

    def detect_api_abuse(self, event):

        # Explicit API abuse event
        if event["event_type"] == "API_ABUSE":

            return self.create_alert(

                "R004",

                "API Abuse",

                "Suspicious API activity detected.",

                "HIGH",

                event

            )

        # Count API requests from the same IP
        api_requests = [

            item for item in self.event_history

            if item["event_type"] == "API_ACCESS"

            and item["ip_address"] == event["ip_address"]

        ]

        if (
            event["event_type"] == "API_ACCESS"
            and len(api_requests) >= API_REQUEST_THRESHOLD
        ):

            return self.create_alert(

                "R004",

                "Excessive API Requests",

                f"High API request frequency detected. "
                f"Count: {len(api_requests)}",

                "HIGH",

                event

            )

        return None


    # ==================================================
    # STEP 10: RULE R005 - SUSPICIOUS DOWNLOAD
    # ==================================================

    def detect_suspicious_download(self, event):

        if event["event_type"] == "SUSPICIOUS_DOWNLOAD":

            return self.create_alert(

                "R005",

                "Suspicious Data Download",

                "Potentially suspicious cloud data download detected.",

                "HIGH",

                event

            )

        return None


    # ==================================================
    # STEP 11: RULE R006 - FAILED LOGIN
    # ==================================================

    def detect_failed_login(self, event):

        if event["event_type"] == "FAILED_LOGIN":

            return self.create_alert(

                "R006",

                "Failed Login Attempt",

                "A failed cloud login attempt was detected.",

                "MEDIUM",

                event

            )

        return None


    # ==================================================
    # STEP 12: RULE R007 - SENSITIVE RESOURCE ACCESS
    # ==================================================

    def detect_sensitive_access(self, event):

        sensitive_resources = [

            "IAM_SERVICE",

            "RDS_DATABASE",

            "S3_BUCKET"

        ]

        if (
            event["event_type"] == "DATA_ACCESS"
            and event["resource"] in sensitive_resources
        ):

            return self.create_alert(

                "R007",

                "Sensitive Resource Access",

                "Access to a sensitive cloud resource detected.",

                "MEDIUM",

                event

            )

        return None


    # ==================================================
    # STEP 13: ANALYZE CLOUD EVENT
    # ==================================================

    # ============================================
    # ANALYZE CLOUD EVENT
    # ============================================

    def analyze_event(self, event):

        alerts = []

        # Convert event timestamp
        current_time = self.parse_timestamp(
            event["timestamp"]
        )

        # Remove old events
        self.clean_old_events(current_time)

        # Add current event to history
        self.event_history.append(event)

        # Execute all detection rules
        detection_results = [

            self.detect_brute_force(
                event, current_time
            ),

            self.detect_unauthorized_access(event),

            self.detect_privilege_escalation(event),

            self.detect_api_abuse(event),

            self.detect_suspicious_download(event),

            self.detect_failed_login(event),

            self.detect_sensitive_access(event)

        ]

        # Keep only detected alerts
        alerts = [
            alert for alert in detection_results
            if alert is not None
        ]

        return alerts

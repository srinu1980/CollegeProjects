from preprocessing.log_processor import process_event


# Valid test event
valid_event = {

    "timestamp": "2026-12-24T11:30:15+00:00",

    "user": "admin",

    "ip_address": "192.168.1.100",

    "event_type": "LOGIN",

    "status": "SUCCESS",

    "resource": "AWS_CONSOLE",

    "severity": "LOW"

}


# Test valid event
result = process_event(valid_event)

if result:

    print("Valid event processed successfully.")

else:

    print("Event processing failed.")


# Test invalid IP
invalid_event = valid_event.copy()

invalid_event["ip_address"] = "invalid-ip"


result = process_event(invalid_event)

if result is None:

    print("Invalid IP correctly rejected.")
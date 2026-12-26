import json

from config import LOG_FILE


# Read generated cloud logs
with open(LOG_FILE, "r", encoding="utf-8") as file:

    logs = json.load(file)


# Display total events
print("Total Cloud Events:", len(logs))


# Count successful activities
successful = [
    event for event in logs
    if event["status"] == "SUCCESS"
]


# Count failed activities
failed = [
    event for event in logs
    if event["status"] == "FAILED"
]


print("Successful Events:", len(successful))

print("Failed Events:", len(failed))


# Display suspicious event types
print("\nSuspicious Activities:")

for event in logs:

    if event["severity"] in ["HIGH", "CRITICAL"]:

        print(
            event["event_type"],
            event["ip_address"],
            event["user"]
        )
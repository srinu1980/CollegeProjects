
# resolution/audit_logger.py

import csv
import os
from datetime import datetime


# Store incident history inside reports folder.
AUDIT_FILE = "reports/incident_execution_history.csv"


def save_incident_history(
    incident_id,
    action,
    approval,
    resolution_status,
    verification_status
):

    # Create reports directory if it does not exist.
    os.makedirs("reports", exist_ok=True)

    file_exists = os.path.isfile(AUDIT_FILE)

    # Open CSV file in append mode.
    with open(
        AUDIT_FILE,
        mode="a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        # Write column headings only for a new file.
        if not file_exists:

            writer.writerow([
                "Timestamp",
                "Incident_ID",
                "Action",
                "Human_Approval",
                "Resolution_Status",
                "Verification_Status"
            ])

        # Save incident execution details.
        writer.writerow([
            datetime.now().isoformat(timespec="seconds"),
            incident_id,
            action,
            approval,
            resolution_status,
            verification_status
        ])

    print("\nIncident history saved successfully.")

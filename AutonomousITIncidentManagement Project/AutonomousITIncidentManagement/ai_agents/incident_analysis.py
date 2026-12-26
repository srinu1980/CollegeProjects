
import pandas as pd
import requests
import json
import os

from datetime import datetime


# ------------------------------------------------
# 1. Configuration
# ------------------------------------------------

MODEL_NAME = "llama3.2:3b"

OLLAMA_URL = "http://localhost:11434/api/generate"

INCIDENT_FILE = "reports/incident_alerts.csv"

LOG_FILE = "logs/app.log"

REPORT_FOLDER = "reports"


# ------------------------------------------------
# 2. Read detected incidents
# ------------------------------------------------

def load_incidents():

    print("\nLoading detected incidents...")

    if not os.path.exists(INCIDENT_FILE):

        print("Incident file not found!")

        print("Execute Part 4 anomaly detection first.")

        return None

    df = pd.read_csv(INCIDENT_FILE)

    if df.empty:

        print("No anomalies found.")

        return None

    print("Total detected incidents:", len(df))

    return df


# ------------------------------------------------
# 3. Select an incident for analysis
# ------------------------------------------------

def select_incident(df):

    # Select the first detected incident
    incident = df.iloc[0].to_dict()

    print("\nSelected Incident:")

    print(incident)

    return incident


# ------------------------------------------------
# 4. Read application logs
# ------------------------------------------------

def read_application_logs():

    print("\nReading application logs...")

    if not os.path.exists(LOG_FILE):

        print("Application log file not found!")

        return "No application logs available."

    with open(LOG_FILE, "r", encoding="utf-8") as file:

        # Read the last 30 lines
        lines = file.readlines()

    recent_logs = lines[-30:]

    return "".join(recent_logs)


# ------------------------------------------------
# 5. Prepare AI prompt
# ------------------------------------------------

def create_prompt(incident, logs):

    # Select relevant incident information
    incident_details = {

        "Incident_ID": incident.get("Incident_ID"),

        "CPU": incident.get("CPU"),

        "Memory": incident.get("Memory"),

        "Disk": incident.get("Disk"),

        "Network_Sent_Rate_MBps":
            incident.get("Network_Sent_Rate_MBps"),

        "Network_Received_Rate_MBps":
            incident.get("Network_Received_Rate_MBps"),

        "Anomaly_Score": incident.get("Anomaly_Score"),

        "Incident_Description":
            incident.get("Incident_Description")

    }

    prompt = f"""
You are an IT Infrastructure Incident Analysis Assistant.

Your responsibility is to analyze server incidents.

Analyze the following incident information.

INCIDENT DETAILS:

{json.dumps(incident_details, indent=4)}

APPLICATION LOGS:

{logs}

Perform the following analysis:

1. Incident Summary
2. Possible Root Causes
3. Supporting Evidence from Metrics and Logs
4. Potential Business Impact
5. Recommended Investigation Steps
6. Suggested Corrective Actions
7. Suggested Severity: Low, Medium, High or Critical

Important instructions:

- Use only the supplied metrics and logs as evidence.
- Distinguish observed facts from possible explanations.
- Do not claim a root cause is confirmed without evidence.
- If logs do not support a conclusion, mention that.
- Do not execute commands or perform system modifications.
- Recommend human verification before corrective actions.

Generate a clear IT incident analysis report.
"""

    return prompt


# ------------------------------------------------
# 6. Send prompt to Ollama
# ------------------------------------------------

def analyze_with_ollama(prompt):

    print("\nSending incident information to Ollama...")

    payload = {

        "model": MODEL_NAME,

        "prompt": prompt,

        "stream": False,

        "options": {
            "temperature": 0.2
        }
    }

    response = requests.post(

        OLLAMA_URL,

        json=payload,

        timeout=300

    )

    response.raise_for_status()

    result = response.json()

    return result["response"]


# ------------------------------------------------
# 7. Save AI incident report
# ------------------------------------------------

def save_report(incident_id, analysis):

    os.makedirs(REPORT_FOLDER, exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        f"incident_analysis_{timestamp}.txt"
    )

    filepath = os.path.join(
        REPORT_FOLDER,
        filename
    )

    with open(
        filepath,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("AUTONOMOUS IT INCIDENT ANALYSIS\n")

        file.write("=" * 50 + "\n\n")

        file.write(f"Incident ID: {incident_id}\n")

        file.write(
            f"Analysis Time: {datetime.now()}\n\n"
        )

        file.write("AI ANALYSIS:\n\n")

        file.write(analysis)

    print("\nReport saved successfully!")

    print("Report location:", filepath)


# ------------------------------------------------
# 8. Main application
# ------------------------------------------------

def main():

    print("\n========================================")

    print(" AI-BASED INCIDENT ANALYSIS SYSTEM ")

    print("========================================")

    # Load incidents
    df = load_incidents()

    if df is None:

        return

    # Select incident
    incident = select_incident(df)

    # Read application logs
    logs = read_application_logs()

    # Prepare AI prompt
    prompt = create_prompt(incident, logs)

    # Analyze using Ollama
    analysis = analyze_with_ollama(prompt)

    # Display analysis
    print("\n========================================")

    print(" AI INCIDENT ANALYSIS RESULT ")

    print("========================================")

    print(analysis)

    # Save report
    save_report(
        incident.get("Incident_ID", "UNKNOWN"),
        analysis
    )

    print("\nAI Incident Analysis Completed!")


# ------------------------------------------------
# 9. Program execution
# ------------------------------------------------

if __name__ == "__main__":

    main()

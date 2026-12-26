
from ai_agents.incident_graph import incident_app


# ==================================================
# MAIN PROGRAM
# ==================================================

def main():

    print("\n========================================")

    print(" AUTONOMOUS IT INCIDENT MANAGEMENT ")

    print("========================================")

    # ------------------------------------------
    # 1. Sample incident input
    # ------------------------------------------

    incident = {

        "incident_id": "INC-1001",

        "cpu": 98,

        "memory": 95,

        "disk": 65,

        "ml_prediction": "Anomaly",

    }

    print("\nIncident Information")

    print("----------------------------")

    print("Incident ID:", incident["incident_id"])

    print("CPU:", incident["cpu"], "%")

    print("Memory:", incident["memory"], "%")

    print("Disk:", incident["disk"], "%")

    print("ML Prediction:", incident["ml_prediction"])

    # ------------------------------------------
    # 2. Get human approval
    # ------------------------------------------

    print("\nA remediation action may be proposed.")

    approval = input(
        "Approve simulated remediation? (yes/no): "
    )

    incident["approved"] = (
        approval.strip().lower() == "yes"
    )

    # ------------------------------------------
    # 3. Execute LangGraph workflow
    # ------------------------------------------

    print("\nStarting Agentic AI workflow...")

    result = incident_app.invoke(incident)

    # ------------------------------------------
    # 4. Display final report
    # ------------------------------------------

    print("\n========================================")

    print(" FINAL INCIDENT REPORT ")

    print("========================================")

    print(result.get("final_report", "No report generated."))


# ==================================================
# PROGRAM ENTRY POINT
# ==================================================

if __name__ == "__main__":

    main()

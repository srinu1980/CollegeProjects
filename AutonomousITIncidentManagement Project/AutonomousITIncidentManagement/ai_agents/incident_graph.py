
from typing import TypedDict
import os
from langgraph.graph import StateGraph, START, END

from langchain_ollama import ChatOllama
from resolution.remediation_actions import execute_remediation
from resolution.health_verification import verify_health
from resolution.audit_logger import save_incident_history

# ==================================================
# 1. CONFIGURATION
# ==================================================

# Change this to the model installed in Ollama.
OLLAMA_MODEL = "llama3.2:3b"

# Set False to test the workflow without Ollama.
USE_OLLAMA = True

llm = ChatOllama(
    model=OLLAMA_MODEL,
    temperature=0
)


# ==================================================
# 2. DEFINE SHARED INCIDENT STATE
# ==================================================

class IncidentState(TypedDict, total=False):


    incident_id: str
    cpu: float
    memory: float
    disk: float

    ml_prediction: str
    root_cause: str
    recommended_action: str

    approved: bool
    approval_required: bool

    resolution_status: str

    # New fields for Part 7
    metrics_before: dict
    metrics_after: dict

    verification_status: str
    verification_message: str
    verification_result: str

    final_report: str

# ==================================================
# 3. AGENT 1 - INCIDENT DETECTION AGENT
# ==================================================

def incident_detection_agent(state: IncidentState):

    print("\n[Agent 1] Incident Detection Agent")

    prediction = state.get(
        "ml_prediction",
        "Normal"
    )

    if prediction == "Anomaly":

        print("Anomaly detected!")

        return {
            "resolution_status": "Investigation Required"
        }

    print("Server is operating normally.")

    return {
        "resolution_status": "No Incident"
    }


# ==================================================
# 4. AGENT 2 - ROOT CAUSE ANALYSIS AGENT
# ==================================================

def root_cause_analysis_agent(state: IncidentState):

    print("\n[Agent 2] Root Cause Analysis Agent")

    cpu = state.get("cpu", 0)

    memory = state.get("memory", 0)

    disk = state.get("disk", 0)

    # Basic context based on available metrics
    metric_context = f"""
    CPU Utilization: {cpu}%
    Memory Utilization: {memory}%
    Disk Utilization: {disk}%
    """

    if USE_OLLAMA:

        prompt = f"""
        You are an IT infrastructure incident analyst.

        Analyze the following server metrics.

        {metric_context}

        Explain:
        1. Which metric is unusual?
        2. What are possible reasons?
        3. What information is still needed?

        Do not claim a confirmed root cause
        without supporting evidence.

        Keep the response simple.
        """

        response = llm.invoke(prompt)

        analysis = str(response.content)

    else:

        # Temporary mock response for workflow testing
        analysis = (
            "High resource utilization detected. "
            "The server logs should be examined "
            "to identify the actual root cause."
        )

    print("Root Cause Analysis Completed")

    return {
        "root_cause": analysis
    }


# ==================================================
# 5. AGENT 3 - RESOLUTION PLANNING AGENT
# ==================================================

def resolution_planning_agent(state: IncidentState):

    print("\n[Agent 3] Resolution Planning Agent")

    cpu = state.get("cpu", 0)

    memory = state.get("memory", 0)

    disk = state.get("disk", 0)

    # Use a predefined action allowlist.
    # Do not let the LLM create shell commands.

    if cpu >= 90:

        action = (
            "SIMULATED_CPU_DIAGNOSTICS"
        )

    elif memory >= 90:

        action = (
            "SIMULATED_MEMORY_DIAGNOSTICS"
        )

    elif disk >= 95:

        action = (
            "SIMULATED_DISK_CLEANUP_PLAN"
        )

    else:

        action = (
            "SIMULATED_GENERAL_DIAGNOSTICS"
        )

    print("Recommended Action:", action)

    return {
        "recommended_action": action,
        "approval_required": True
    }


# ==================================================
# 6. APPROVAL CHECK
# ==================================================

def human_approval_agent(state: IncidentState):

    print("\n[Human Approval Check]")

    if state.get("approved", False):

        print("Action approved by authorized user.")

        return {
            "resolution_status": "Approved"
        }

    print("Action not approved.")

    return {
        "resolution_status": "Awaiting Approval"
    }


# ==================================================
# 7. AGENT 4 - RESOLUTION AGENT
# ==================================================


# Automated remediation agent

def resolution_agent(state):

    print("\n========== RESOLUTION AGENT ==========")

    # Capture original metrics.
    before_metrics = {
        "cpu": state.get("cpu", 0),
        "memory": state.get("memory", 0),
        "disk": state.get("disk", 0)
    }

    # Check human approval.
    if not state.get("approved", False):

        print("Human approval denied.")

        return {
            "resolution_status": "Not Executed - Approval Denied",
            "metrics_before": before_metrics,
            "metrics_after": before_metrics.copy()
        }

    # Get approved remediation action.
    action_name = state.get("recommended_action")

    print("Selected Action:", action_name)

    # Execute predefined simulated remediation.
    after_metrics = execute_remediation(
        action_name,
        before_metrics
    )

    print("Simulated remediation completed.")

    return {
        "resolution_status": "Simulated Action Completed",
        "metrics_before": before_metrics,
        "metrics_after": after_metrics
    }
# ==================================================
# 8. AGENT 5 - VERIFICATION AGENT
# ==================================================


# Health verification agent
def verification_agent(state):

    print("DEBUG - Verification State:", state)
    print("\n========== VERIFICATION AGENT ==========")

    # Safely retrieve metrics.
    before_metrics = state.get("metrics_before")

    after_metrics = state.get("metrics_after")

    resolution_status = state.get("resolution_status")

    # Check whether remediation was executed.
    if (
        resolution_status != "Simulated Action Completed"
        or before_metrics is None
        or after_metrics is None
    ):

        verification_status = "NOT_VERIFIED"

        verification_message = (
            "Remediation was not executed or metrics are unavailable."
        )

    else:

        # Compare before-and-after metrics.
        result = verify_health(
            before_metrics,
            after_metrics
        )

        verification_status = result["verification_status"]

        verification_message = result["verification_message"]

    # Save audit history.
    save_incident_history(
        incident_id=state.get("incident_id", "UNKNOWN"),
        action=state.get("recommended_action", "None"),
        approval=state.get("approved", False),
        resolution_status=resolution_status or "Not Executed",
        verification_status=verification_status
    )

    return {
        "verification_status": verification_status,
        "verification_message": verification_message,
        "verification_result": verification_status
    }

# ==================================================
# 9. INCIDENT REPORT AGENT
# ==================================================

def incident_report_agent(state):

    print("\n========== INCIDENT REPORT AGENT ==========")

    # Generate the final incident report.
    report = f"""
========== FINAL INCIDENT REPORT ==========

Incident ID: {state.get("incident_id")}

Root Cause:
{state.get("root_cause")}

Recommended Action:
{state.get("recommended_action")}

Human Approval:
{state.get("approved")}

Resolution Status:
{state.get("resolution_status")}

Verification Status:
{state.get("verification_status")}

Verification Details:
{state.get("verification_message")}

===========================================
"""

    # Create reports folder if necessary.
    os.makedirs("reports", exist_ok=True)

    # Save incident report.
    report_file = os.path.join(
        "reports",
        state.get("incident_id", "incident") + ".txt"
    )

    with open(report_file, "w", encoding="utf-8") as file:
        file.write(report)

    print("Report saved:", report_file)
    print(report)

    # Return final report to LangGraph state.
    return {
        "final_report": report
    }

# ==================================================
# 10. CONDITIONAL ROUTING
# ==================================================

def check_incident(state: IncidentState):

    if state.get("ml_prediction") == "Anomaly":

        return "investigate"

    return "report"


def check_approval(state: IncidentState):

    if state.get("approved", False):

        return "execute"

    return "verify"


# ==================================================
# 11. BUILD LANGGRAPH WORKFLOW
# ==================================================

def build_incident_graph():

    workflow = StateGraph(IncidentState)

    # Register all workflow nodes
    workflow.add_node(
        "detection",
        incident_detection_agent
    )

    workflow.add_node(
        "root_cause",
        root_cause_analysis_agent
    )

    workflow.add_node(
        "planning",
        resolution_planning_agent
    )

    workflow.add_node(
        "approval",
        human_approval_agent
    )

    workflow.add_node(
        "resolution",
        resolution_agent
    )

    workflow.add_node(
        "verification",
        verification_agent
    )

    workflow.add_node(
        "report",
        incident_report_agent
    )

    # Starting point
    workflow.add_edge(
        START,
        "detection"
    )

    # Check whether an anomaly exists
    workflow.add_conditional_edges(
        "detection",
        check_incident,
        {
            "investigate": "root_cause",
            "report": "report"
        }
    )

    # Normal incident investigation sequence
    workflow.add_edge(
        "root_cause",
        "planning"
    )

    workflow.add_edge(
        "planning",
        "approval"
    )

    # Continue only if approved
    workflow.add_conditional_edges(
        "approval",
        check_approval,
        {
            "execute": "resolution",
            "verify": "verification"
        }
    )

    workflow.add_edge(
        "resolution",
        "verification"
    )

    workflow.add_edge(
        "verification",
        "report"
    )

    workflow.add_edge(
        "report",
        END
    )

    # Compile workflow
    app = workflow.compile()

    return app


# ==================================================
# 12. CREATE GRAPH OBJECT
# ==================================================

incident_app = build_incident_graph()

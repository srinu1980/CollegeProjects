
# dashboard/app.py

import os
import glob
from datetime import datetime

import streamlit as st
import pandas as pd
import plotly.express as px

# Existing project modules
from data_collection.live_monitor import collect_system_metrics
from incident_detection.predict_live import predict_live_anomaly
from ai_agents.incident_graph import incident_app


# --------------------------------------------------
# APPLICATION CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Autonomous IT Incident Management",
    page_icon="🖥️",
    layout="wide"
)

REPORT_FOLDER = "reports"

LIVE_HISTORY_FILE = os.path.join(
    REPORT_FOLDER,
    "live_metrics_history.csv"
)


# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

if "metrics_history" not in st.session_state:
    st.session_state.metrics_history = []

if "current_metrics" not in st.session_state:
    st.session_state.current_metrics = None

if "prediction" not in st.session_state:
    st.session_state.prediction = None

if "anomaly_score" not in st.session_state:
    st.session_state.anomaly_score = None

if "pending_incident" not in st.session_state:
    st.session_state.pending_incident = None

if "final_report" not in st.session_state:
    st.session_state.final_report = None


# --------------------------------------------------
# SAVE LIVE MONITORING HISTORY
# --------------------------------------------------

def save_live_metrics(incident_id, metrics, phase):

    os.makedirs(REPORT_FOLDER, exist_ok=True)

    file_exists = os.path.isfile(LIVE_HISTORY_FILE)

    with open(
        LIVE_HISTORY_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        import csv

        writer = csv.writer(file)

        if not file_exists:

            writer.writerow([
                "Incident_ID",
                "Timestamp",
                "Phase",
                "CPU",
                "Memory",
                "Disk",
                "Network_Sent_MBps",
                "Network_Received_MBps"
            ])

        writer.writerow([
            incident_id,
            metrics["timestamp"],
            phase,
            metrics["cpu"],
            metrics["memory"],
            metrics["disk"],
            metrics["network_sent_rate"],
            metrics["network_received_rate"]
        ])


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("🖥️ Autonomous IT Incident Management")

st.caption(
    "Real-Time Infrastructure Monitoring | "
    "ML Anomaly Detection | Agentic AI"
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Dashboard Section",
    [
        "Overview",
        "Incident Management",
        "Reports and History"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Monitoring uses actual system metrics. "
    "Remediation actions in this academic prototype "
    "are simulated."
)


# --------------------------------------------------
# COLLECT METRICS AND RUN ML PREDICTION
# --------------------------------------------------

def collect_and_detect():

    # Collect actual system metrics.
    metrics = collect_system_metrics()

    # Run the trained Isolation Forest model.
    result = predict_live_anomaly(metrics)

    # Generate an incident ID.
    incident_id = (
        "INC-" + datetime.now().strftime("%Y%m%d%H%M%S")
    )

    # Store results in Streamlit session.
    st.session_state.current_metrics = metrics

    st.session_state.prediction = result["prediction"]

    st.session_state.anomaly_score = result["anomaly_score"]

    # Store monitoring history.
    st.session_state.metrics_history.append(metrics)

    # Keep the latest 100 observations in memory.
    st.session_state.metrics_history = (
        st.session_state.metrics_history[-100:]
    )

    # Save actual observed metrics.
    save_live_metrics(
        incident_id,
        metrics,
        "BEFORE"
    )

    # Prepare incident information if anomaly is detected.
    if result["prediction"] == "Anomaly":

        st.session_state.pending_incident = {
            "incident_id": incident_id,
            "cpu": metrics["cpu"],
            "memory": metrics["memory"],
            "disk": metrics["disk"],
            "ml_prediction": result["prediction"]
        }

        st.session_state.final_report = None

    else:

        st.session_state.pending_incident = None

        st.session_state.final_report = None


# --------------------------------------------------
# OVERVIEW PAGE
# --------------------------------------------------

if page == "Overview":

    st.header("Infrastructure Monitoring")

    if st.button(
        "Collect Metrics and Detect Anomaly",
        type="primary"
    ):

        try:

            collect_and_detect()

            st.success("Monitoring cycle completed.")

        except Exception as error:

            st.error(f"Monitoring error: {error}")

    metrics = st.session_state.current_metrics

    if metrics is not None:

        st.subheader("Current System Metrics")

        # Display four monitoring values.
        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "CPU Usage",
            f'{metrics["cpu"]:.2f}%'
        )

        col2.metric(
            "Memory Usage",
            f'{metrics["memory"]:.2f}%'
        )

        col3.metric(
            "Disk Usage",
            f'{metrics["disk"]:.2f}%'
        )

        col4.metric(
            "Network Received",
            f'{metrics["network_received_rate"]:.3f} MB/s'
        )

        st.divider()

        st.subheader("ML Anomaly Detection")

        if st.session_state.prediction == "Anomaly":

            st.error("Anomaly Detected")

        else:

            st.success("System Classified as Normal")

        st.metric(
            "Anomaly Score",
            f'{st.session_state.anomaly_score:.5f}'
        )

        st.caption(
            "The score is the Isolation Forest decision function "
            "value; lower values indicate more abnormal observations."
        )

        st.divider()

        st.subheader("Resource Utilization")

        # Convert current metrics into chart data.
        chart_data = pd.DataFrame({
            "Resource": ["CPU", "Memory", "Disk"],
            "Usage": [
                metrics["cpu"],
                metrics["memory"],
                metrics["disk"]
            ]
        })

        fig = px.bar(
            chart_data,
            x="Resource",
            y="Usage",
            title="Current Resource Utilization (%)",
            range_y=[0, 100],
            text_auto=".2f"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # Display monitoring history.
        history = st.session_state.metrics_history

        if history:

            st.subheader("Monitoring Trend")

            history_df = pd.DataFrame(history)

            fig = px.line(
                history_df,
                x="timestamp",
                y=["cpu", "memory", "disk"],
                title="Resource Utilization Over Time"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    else:

        st.info(
            "Click 'Collect Metrics and Detect Anomaly' "
            "to start system monitoring."
        )


# --------------------------------------------------
# INCIDENT MANAGEMENT PAGE
# --------------------------------------------------

elif page == "Incident Management":

    st.header("Incident Management")

    incident = st.session_state.pending_incident

    if incident is None:

        st.info(
            "No pending anomaly. Go to Overview and collect "
            "system metrics to run anomaly detection."
        )

    else:

        st.error("Anomaly detected. Human approval is required.")

        st.write("Incident ID:", incident["incident_id"])

        st.write("CPU:", incident["cpu"], "%")

        st.write("Memory:", incident["memory"], "%")

        st.write("Disk:", incident["disk"], "%")

        st.divider()

        st.subheader("Human Approval")

        st.warning(
            "The remediation actions are simulated. "
            "No actual operating-system changes will be performed."
        )

        col1, col2 = st.columns(2)

        # ------------------------------------------
        # APPROVE REMEDIATION
        # ------------------------------------------

        with col1:

            if st.button(
                "Approve Remediation",
                type="primary"
            ):

                try:

                    # Set approval to True.
                    incident["approved"] = True

                    # Execute LangGraph workflow.
                    result = incident_app.invoke(incident)

                    # Save final report in session.
                    st.session_state.final_report = result.get(
                        "final_report",
                        "No report generated."
                    )

                    # Clear pending incident.
                    st.session_state.pending_incident = None

                    st.success(
                        "Approved workflow execution completed."
                    )

                    st.rerun()

                except Exception as error:

                    st.error(
                        f"Workflow execution failed: {error}"
                    )

        # ------------------------------------------
        # REJECT REMEDIATION
        # ------------------------------------------

        with col2:

            if st.button("Reject Remediation"):

                try:

                    # Set approval to False.
                    incident["approved"] = False

                    # Invoke workflow to record rejection.
                    result = incident_app.invoke(incident)

                    st.session_state.final_report = result.get(
                        "final_report",
                        "No report generated."
                    )

                    st.session_state.pending_incident = None

                    st.warning(
                        "Remediation rejected. No action executed."
                    )

                    st.rerun()

                except Exception as error:

                    st.error(
                        f"Workflow execution failed: {error}"
                    )

    # Display latest incident report.
    if st.session_state.final_report:

        st.divider()

        st.subheader("Latest Incident Report")

        st.text(st.session_state.final_report)


# --------------------------------------------------
# REPORTS AND HISTORY PAGE
# --------------------------------------------------

elif page == "Reports and History":

    st.header("Reports and Incident History")

    # Display live monitoring history.
    if os.path.exists(LIVE_HISTORY_FILE):

        st.subheader("Live Monitoring History")

        history_df = pd.read_csv(LIVE_HISTORY_FILE)

        st.dataframe(
            history_df.tail(100),
            use_container_width=True
        )

        csv_data = history_df.to_csv(index=False)

        st.download_button(
            "Download Monitoring History",
            data=csv_data,
            file_name="live_metrics_history.csv",
            mime="text/csv"
        )

    else:

        st.info("No monitoring history available.")

    st.divider()

    # Display incident execution history.
    audit_file = os.path.join(
        REPORT_FOLDER,
        "incident_execution_history.csv"
    )

    if os.path.exists(audit_file):

        st.subheader("Incident Execution History")

        audit_df = pd.read_csv(audit_file)

        st.dataframe(
            audit_df,
            use_container_width=True
        )

        st.download_button(
            "Download Incident History",
            data=audit_df.to_csv(index=False),
            file_name="incident_execution_history.csv",
            mime="text/csv"
        )

    else:

        st.info("No incident execution history available.")

    st.divider()

    # List generated text reports.
    st.subheader("Generated Incident Reports")

    report_files = glob.glob(
        os.path.join(REPORT_FOLDER, "INC-*.txt")
    )

    if report_files:

        for report_file in sorted(report_files, reverse=True):

            report_name = os.path.basename(report_file)

            with open(
                report_file,
                "r",
                encoding="utf-8"
            ) as file:

                report_content = file.read()

            with st.expander(report_name):

                st.text(report_content)

                st.download_button(
                    f"Download {report_name}",
                    data=report_content,
                    file_name=report_name,
                    mime="text/plain",
                    key=report_name
                )

    else:

        st.info("No incident reports generated yet.")

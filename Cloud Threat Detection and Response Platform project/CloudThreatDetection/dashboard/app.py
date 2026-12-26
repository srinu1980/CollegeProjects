
import streamlit as st
import pandas as pd


from dashboard.database_service import (
    get_all_alerts,
    get_alert_statistics,
    update_alert_status,
    get_response_history
)

from dashboard.charts import (
    create_severity_chart,
    create_status_chart,
    create_threat_chart
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Cloud Threat Detection Dashboard",
    page_icon="🛡️",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main-title {
    font-size: 30px;
    font-weight: bold;
}

.subtitle {
    color: gray;
    font-size: 15px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">'
    '🛡️ Cloud Threat Detection and Response Platform'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Real-Time Security Monitoring Dashboard'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Dashboard Page",
    [
        "Overview",
        "Security Alerts",
        "Threat Analytics",
        "Incident Response"
    ]
)


# --------------------------------------------------
# REFRESH BUTTON
# --------------------------------------------------

if st.sidebar.button("Refresh Dashboard"):

    st.rerun()


# --------------------------------------------------
# DATABASE ACCESS
# --------------------------------------------------

try:

    alerts_df = get_all_alerts()

    statistics = get_alert_statistics()

    response_df = get_response_history()

except Exception as error:

    st.error(
        "Unable to read the project database. "
        "Make sure Part 6 and Part 7 have created "
        "their database tables."
    )

    st.exception(error)

    st.stop()


# --------------------------------------------------
# OVERVIEW PAGE
# --------------------------------------------------

if page == "Overview":

    st.header("Security Overview")

    # Metric cards
    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Total Alerts",
        statistics["total_alerts"]
    )

    col2.metric(
        "Critical Alerts",
        statistics["critical_alerts"]
    )

    col3.metric(
        "High Alerts",
        statistics["high_alerts"]
    )

    col4.metric(
        "Open Alerts",
        statistics["open_alerts"]
    )

    col5.metric(
        "Resolved Alerts",
        statistics["resolved_alerts"]
    )

    st.divider()

    st.subheader("Recent Security Alerts")

    if not alerts_df.empty:

        st.dataframe(
            alerts_df.head(10),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No security alerts available.")


# --------------------------------------------------
# SECURITY ALERTS PAGE
# --------------------------------------------------

elif page == "Security Alerts":

    st.header("Security Alert Management")

    if not alerts_df.empty:

        # Severity filter
        severity_options = [
            "ALL",
            "CRITICAL",
            "HIGH",
            "MEDIUM",
            "LOW"
        ]

        selected_severity = st.selectbox(
            "Filter by Severity",
            severity_options
        )

        filtered_df = alerts_df.copy()

        if selected_severity != "ALL":

            filtered_df = filtered_df[
                filtered_df["severity"]
                == selected_severity
            ]

        # Status filter
        status_options = [
            "ALL",
            "OPEN",
            "INVESTIGATING",
            "RESOLVED"
        ]

        selected_status = st.selectbox(
            "Filter by Status",
            status_options
        )

        if selected_status != "ALL":

            filtered_df = filtered_df[
                filtered_df["status"]
                == selected_status
            ]

        # Search
        search_text = st.text_input(
            "Search by User, IP or Threat"
        )

        if search_text:

            mask = (
                filtered_df["user"].fillna("").astype(str)
                .str.contains(search_text, case=False)
                |
                filtered_df["ip_address"].fillna("").astype(str)
                .str.contains(search_text, case=False)
                |
                filtered_df["threat_name"].fillna("").astype(str)
                .str.contains(search_text, case=False)
            )

            filtered_df = filtered_df[mask]

        st.write(
            "Matching Alerts:",
            len(filtered_df)
        )

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        # Update alert status
        st.divider()

        st.subheader("Update Alert Status")

        alert_ids = alerts_df["alert_id"].dropna().tolist()

        if alert_ids:

            selected_alert = st.selectbox(
                "Select Alert ID",
                alert_ids,
                key="selected_alert_id"
            )

            selected_new_status = st.selectbox(
                "New Status",
                [
                    "OPEN",
                    "INVESTIGATING",
                    "RESOLVED"
                ],
                key="new_alert_status"
            )

            if st.button("Update Alert"):

                success = update_alert_status(
                    selected_alert,
                    selected_new_status
                )

                if success:

                    st.success(
                        "Alert status updated successfully."
                    )

                    st.rerun()

                else:

                    st.error("Unable to update alert.")

    else:

        st.info("No security alerts available.")


# --------------------------------------------------
# THREAT ANALYTICS PAGE
# --------------------------------------------------

elif page == "Threat Analytics":

    st.header("Threat Analytics")

    if not alerts_df.empty:

        col1, col2 = st.columns(2)

        with col1:

            severity_chart = create_severity_chart(
                alerts_df
            )

            if severity_chart:

                st.plotly_chart(
                    severity_chart,
                    use_container_width=True
                )

        with col2:

            status_chart = create_status_chart(
                alerts_df
            )

            if status_chart:

                st.plotly_chart(
                    status_chart,
                    use_container_width=True
                )

        threat_chart = create_threat_chart(
            alerts_df
        )

        if threat_chart:

            st.plotly_chart(
                threat_chart,
                use_container_width=True
            )

    else:

        st.info("No threat data available for analytics.")


# --------------------------------------------------
# INCIDENT RESPONSE PAGE
# --------------------------------------------------

elif page == "Incident Response":

    st.header("Automated Incident Response History")

    if not response_df.empty:

        st.metric(
            "Total Response Actions",
            len(response_df)
        )

        st.dataframe(
            response_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No incident response records available.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Cloud Threat Detection and Response Platform | "
    "Python + Machine Learning + SQLite + Streamlit"
)


import plotly.express as px


def create_severity_chart(alerts_df):

    """
    Create threat severity distribution chart.
    """

    if alerts_df.empty:
        return None

    severity_counts = (
        alerts_df["severity"]
        .value_counts()
        .reset_index()
    )

    severity_counts.columns = [
        "Severity",
        "Count"
    ]

    fig = px.pie(
        severity_counts,
        names="Severity",
        values="Count",
        title="Threat Severity Distribution",
        hole=0.4
    )

    return fig


def create_status_chart(alerts_df):

    """
    Create alert status distribution chart.
    """

    if alerts_df.empty:
        return None

    status_counts = (
        alerts_df["status"]
        .value_counts()
        .reset_index()
    )

    status_counts.columns = [
        "Status",
        "Count"
    ]

    fig = px.bar(
        status_counts,
        x="Status",
        y="Count",
        title="Security Alert Status",
        text="Count"
    )

    return fig


def create_threat_chart(alerts_df):

    """
    Create threat type distribution chart.
    """

    if alerts_df.empty:
        return None

    threat_counts = (
        alerts_df["threat_name"]
        .value_counts()
        .reset_index()
    )

    threat_counts.columns = [
        "Threat",
        "Count"
    ]

    fig = px.bar(
        threat_counts,
        x="Threat",
        y="Count",
        title="Threat Type Distribution",
        text="Count"
    )

    fig.update_layout(
        xaxis_title="Threat Type",
        yaxis_title="Number of Alerts"
    )

    return fig


# resolution/remediation_actions.py

"""
Predefined remediation actions for the IT incident project.

IMPORTANT:
These actions simulate remediation.
They do not modify the actual operating system.
"""


def simulate_cpu_remediation(metrics):
    """Simulate improvement in CPU utilization."""

    print("Executing simulated CPU remediation...")

    updated_metrics = metrics.copy()

    # Simulate a reduction in CPU utilization.
    updated_metrics["cpu"] = max(
        10, updated_metrics["cpu"] - 50
    )

    return updated_metrics


def simulate_memory_remediation(metrics):
    """Simulate improvement in memory utilization."""

    print("Executing simulated memory remediation...")

    updated_metrics = metrics.copy()

    # Simulate a reduction in memory utilization.
    updated_metrics["memory"] = max(
        10, updated_metrics["memory"] - 45
    )

    return updated_metrics


def simulate_disk_remediation(metrics):
    """Simulate improvement in disk utilization."""

    print("Executing simulated disk remediation...")

    updated_metrics = metrics.copy()

    # Simulate a reduction in disk utilization.
    updated_metrics["disk"] = max(
        10, updated_metrics["disk"] - 30
    )

    return updated_metrics


def simulate_general_remediation(metrics):
    """Simulate general diagnostic remediation."""

    print("Executing simulated general remediation...")

    updated_metrics = metrics.copy()

    # Simulate a small improvement in resource utilization.
    updated_metrics["cpu"] = max(
        10, updated_metrics["cpu"] - 20
    )

    updated_metrics["memory"] = max(
        10, updated_metrics["memory"] - 20
    )

    return updated_metrics


# Only these predefined actions are permitted.
REMEDIATION_ACTIONS = {
    "SIMULATED_CPU_DIAGNOSTICS": simulate_cpu_remediation,
    "SIMULATED_MEMORY_DIAGNOSTICS": simulate_memory_remediation,
    "SIMULATED_DISK_CLEANUP_PLAN": simulate_disk_remediation,
    "SIMULATED_GENERAL_DIAGNOSTICS": simulate_general_remediation,
}


def execute_remediation(action_name, metrics):
    """
    Execute only an action registered in the allowlist.
    """

    action = REMEDIATION_ACTIONS.get(action_name)

    if action is None:
        raise ValueError(
            f"Unauthorized remediation action: {action_name}"
        )

    return action(metrics)

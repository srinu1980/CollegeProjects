
# resolution/health_verification.py

"""
Verifies system health using before-and-after metrics.

The current project uses simulated post-remediation metrics.
This is not proof of real server recovery.
"""


def verify_health(before_metrics, after_metrics):

    print("\n========== HEALTH VERIFICATION ==========")

    # Display initial metrics.
    print("\nMetrics Before Remediation:")

    print("CPU Usage:", before_metrics["cpu"], "%")
    print("Memory Usage:", before_metrics["memory"], "%")
    print("Disk Usage:", before_metrics["disk"], "%")

    # Display updated metrics.
    print("\nMetrics After Remediation:")

    print("CPU Usage:", after_metrics["cpu"], "%")
    print("Memory Usage:", after_metrics["memory"], "%")
    print("Disk Usage:", after_metrics["disk"], "%")

    # Define acceptable thresholds.
    cpu_healthy = after_metrics["cpu"] < 90
    memory_healthy = after_metrics["memory"] < 90
    disk_healthy = after_metrics["disk"] < 95

    # Check whether all monitored metrics are healthy.
    if cpu_healthy and memory_healthy and disk_healthy:

        status = "SIMULATED_RECOVERY_SUCCESS"

        message = (
            "Simulated metrics are within the configured thresholds."
        )

    else:

        status = "SIMULATED_RECOVERY_FAILED"

        message = (
            "One or more simulated metrics remain above the thresholds."
        )

    print("\nVerification Status:", status)
    print("Result:", message)

    return {
        "verification_status": status,
        "verification_message": message
    }


# data_collection/live_monitor.py

import psutil
import time
from datetime import datetime
from pathlib import Path


def collect_system_metrics():

    """
    Collect actual CPU, memory, disk and network metrics.
    """

    # Capture initial network statistics.
    network_before = psutil.net_io_counters()

    # Measure CPU utilization for one second.
    cpu_usage = psutil.cpu_percent(interval=1)

    # Collect memory utilization.
    memory_usage = psutil.virtual_memory().percent

    # Collect disk utilization for the system drive.
    disk_path = Path.home().anchor

    disk_usage = psutil.disk_usage(disk_path).percent

    # Capture network statistics after CPU measurement.
    network_after = psutil.net_io_counters()

    # Calculate actual elapsed time.
    # This is a small sampling interval.
    elapsed = 1.0

    sent_rate = (
        network_after.bytes_sent - network_before.bytes_sent
    ) / (1024 * 1024 * elapsed)

    received_rate = (
        network_after.bytes_recv - network_before.bytes_recv
    ) / (1024 * 1024 * elapsed)

    # Prepare metrics for the ML model.
    metrics = {
        "timestamp": datetime.now().isoformat(
            timespec="seconds"
        ),
        "cpu": cpu_usage,
        "memory": memory_usage,
        "disk": disk_usage,
        "network_sent_rate": max(0, sent_rate),
        "network_received_rate": max(0, received_rate)
    }

    return metrics


if __name__ == "__main__":

    while True:

        metrics = collect_system_metrics()

        print("\nCurrent System Metrics:")
        print(metrics)

        time.sleep(5)

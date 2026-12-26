
import psutil
import time
import csv
import os
from datetime import datetime
from pathlib import Path

# ------------------------------------------------
# 1. Configuration
# ------------------------------------------------

# CSV file location
DATASET_FILE = "dataset/server_metrics.csv"

# Monitoring interval in seconds
MONITOR_INTERVAL = 5


# ------------------------------------------------
# 2. Create CSV dataset
# ------------------------------------------------

def create_dataset():

    # Create dataset folder if it does not exist
    os.makedirs("dataset", exist_ok=True)

    # Create CSV file with column headings
    if not os.path.exists(DATASET_FILE):

        with open(DATASET_FILE, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Timestamp",
                "CPU",
                "Memory",
                "Disk",
                "Network_Sent_MB",
                "Network_Received_MB",
                "Network_Sent_Rate_MBps",
                "Network_Received_Rate_MBps"
            ])

        print("Dataset created successfully!")


# ------------------------------------------------
# 3. Collect system metrics
# ------------------------------------------------

def collect_system_metrics():

    # Current timestamp
    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    # CPU utilization percentage
    cpu = psutil.cpu_percent(interval=1)

    # Memory utilization percentage
    memory = psutil.virtual_memory().percent

    # Get the current disk drive
    disk_path = Path.home().anchor

    # Disk utilization percentage
    disk = psutil.disk_usage(disk_path).percent

    # Get network statistics
    network = psutil.net_io_counters()

    # Total network data transferred (MB)
    sent_mb = network.bytes_sent / (1024 * 1024)

    received_mb = network.bytes_recv / (1024 * 1024)

    metrics = {
        "Timestamp": timestamp,
        "CPU": cpu,
        "Memory": memory,
        "Disk": disk,
        "Network_Sent_MB": round(sent_mb, 2),
        "Network_Received_MB": round(received_mb, 2)
    }

    return metrics, network.bytes_sent, network.bytes_recv


# ------------------------------------------------
# 4. Save metrics into CSV
# ------------------------------------------------

def save_metrics(metrics):

    with open(DATASET_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            metrics["Timestamp"],
            metrics["CPU"],
            metrics["Memory"],
            metrics["Disk"],
            metrics["Network_Sent_MB"],
            metrics["Network_Received_MB"],
            metrics["Network_Sent_Rate_MBps"],
            metrics["Network_Received_Rate_MBps"]
        ])


# ------------------------------------------------
# 5. Display monitoring information
# ------------------------------------------------

def display_metrics(metrics):

    print("\n----------------------------------------")

    print(" IT INFRASTRUCTURE MONITORING")

    print("----------------------------------------")

    print("Timestamp       :", metrics["Timestamp"])

    print("CPU Usage       :", metrics["CPU"], "%")

    print("Memory Usage    :", metrics["Memory"], "%")

    print("Disk Usage      :", metrics["Disk"], "%")

    print("Network Sent    :", metrics["Network_Sent_MB"], "MB")

    print("Network Received:", metrics["Network_Received_MB"], "MB")

    print("Send Rate       :", metrics["Network_Sent_Rate_MBps"], "MB/s")

    print("Receive Rate    :", metrics["Network_Received_Rate_MBps"], "MB/s")

    print("----------------------------------------")


# ------------------------------------------------
# 6. Start monitoring
# ------------------------------------------------

def start_monitoring():

    create_dataset()

    print("\nStarting IT Infrastructure Monitoring...")

    previous_sent = None
    previous_received = None

    try:

        while True:

            # Collect current system metrics
            metrics, current_sent, current_received = (
                collect_system_metrics()
            )

            # Calculate network transfer rates
            if previous_sent is None:

                sent_rate = 0
                received_rate = 0

            else:

                elapsed = MONITOR_INTERVAL + 1

                sent_rate = (
                    max(0, current_sent - previous_sent)
                    / (1024 * 1024 * elapsed)
                )

                received_rate = (
                    max(0, current_received - previous_received)
                    / (1024 * 1024 * elapsed)
                )

            metrics["Network_Sent_Rate_MBps"] = round(
                sent_rate, 4
            )

            metrics["Network_Received_Rate_MBps"] = round(
                received_rate, 4
            )

            # Save network counters for next calculation
            previous_sent = current_sent
            previous_received = current_received

            # Display metrics
            display_metrics(metrics)

            # Save metrics into CSV
            save_metrics(metrics)

            # Wait before next monitoring cycle
            time.sleep(MONITOR_INTERVAL)

    except KeyboardInterrupt:

        print("\nMonitoring stopped by user.")

        print("Monitoring data saved successfully.")


# ------------------------------------------------
# 7. Main execution
# ------------------------------------------------

if __name__ == "__main__":

    start_monitoring()

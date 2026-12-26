
import pandas as pd
import numpy as np
import os

# ---------------------------------------------
# Configuration
# ---------------------------------------------

DATASET_FOLDER = "dataset"

os.makedirs(DATASET_FOLDER, exist_ok=True)

# Use a fixed random seed for repeatable results
rng = np.random.default_rng(42)


# ---------------------------------------------
# 1. Generate normal server metrics
# ---------------------------------------------

def generate_normal_data(count):

    data = pd.DataFrame({

        "CPU": rng.normal(35, 10, count),

        "Memory": rng.normal(55, 10, count),

        "Disk": rng.normal(50, 8, count),

        "Network_Sent_Rate_MBps": rng.normal(2, 0.8, count),

        "Network_Received_Rate_MBps": rng.normal(3, 1, count)

    })

    # Keep percentage metrics within 0 to 100
    for column in ["CPU", "Memory", "Disk"]:

        data[column] = data[column].clip(0, 100)

    # Network rates cannot be negative
    network_columns = [
        "Network_Sent_Rate_MBps",
        "Network_Received_Rate_MBps"
    ]

    for column in network_columns:

        data[column] = data[column].clip(lower=0)

    return data.round(2)


# ---------------------------------------------
# 2. Generate abnormal server metrics
# ---------------------------------------------

def generate_anomaly_data():

    anomalies = [

        # High CPU utilization
        {
            "CPU": 98,
            "Memory": 58,
            "Disk": 50,
            "Network_Sent_Rate_MBps": 2,
            "Network_Received_Rate_MBps": 3
        },

        # High memory utilization
        {
            "CPU": 45,
            "Memory": 97,
            "Disk": 52,
            "Network_Sent_Rate_MBps": 2,
            "Network_Received_Rate_MBps": 3
        },

        # High disk utilization
        {
            "CPU": 40,
            "Memory": 55,
            "Disk": 99,
            "Network_Sent_Rate_MBps": 2,
            "Network_Received_Rate_MBps": 3
        },

        # Unusual network activity
        {
            "CPU": 50,
            "Memory": 60,
            "Disk": 55,
            "Network_Sent_Rate_MBps": 150,
            "Network_Received_Rate_MBps": 180
        },

        # Multiple abnormal metrics
        {
            "CPU": 99,
            "Memory": 96,
            "Disk": 98,
            "Network_Sent_Rate_MBps": 120,
            "Network_Received_Rate_MBps": 160
        }
    ]

    return pd.DataFrame(anomalies)


# ---------------------------------------------
# 3. Generate training dataset
# ---------------------------------------------

def create_training_dataset():

    # Training data contains normal observations
    training_data = generate_normal_data(1000)

    training_data.to_csv(
        os.path.join(DATASET_FOLDER, "training_metrics.csv"),
        index=False
    )

    print("Training dataset created successfully!")

    print("Total training records:", len(training_data))


# ---------------------------------------------
# 4. Generate testing dataset
# ---------------------------------------------

def create_testing_dataset():

    normal_data = generate_normal_data(100)

    anomaly_data = generate_anomaly_data()

    # Label is retained for testing only.
    # It will NOT be given to the ML model.
    normal_data["Actual_Label"] = "Normal"

    anomaly_data["Actual_Label"] = "Anomaly"

    test_data = pd.concat(
        [normal_data, anomaly_data],
        ignore_index=True
    )

    test_data.to_csv(
        os.path.join(DATASET_FOLDER, "test_metrics.csv"),
        index=False
    )

    print("\nTesting dataset created successfully!")

    print("Normal records:", len(normal_data))

    print("Anomaly records:", len(anomaly_data))

    print("Total test records:", len(test_data))


# ---------------------------------------------
# 5. Main execution
# ---------------------------------------------

if __name__ == "__main__":

    create_training_dataset()

    create_testing_dataset()

    print("\nSynthetic datasets generated successfully!")

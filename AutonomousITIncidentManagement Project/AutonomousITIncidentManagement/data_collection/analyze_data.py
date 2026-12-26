
# ----------------------------------------------------
# PROJECT:
# Autonomous IT Incident Detection and Resolution
# Using AI Agents
#
# MODULE:
# Data Analysis and Visualization
# ----------------------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os


# ----------------------------------------------------
# 1. Configuration
# ----------------------------------------------------

DATASET_FILE = "dataset/server_metrics.csv"

REPORT_FOLDER = "reports"


# ----------------------------------------------------
# 2. Read monitoring dataset
# ----------------------------------------------------

def load_dataset():

    print("\nLoading Server Monitoring Dataset...")

    # Check whether the CSV file exists
    if not os.path.exists(DATASET_FILE):

        print("Dataset file not found!")

        print("Run the monitoring application first.")

        return None

    # Read CSV file using Pandas
    df = pd.read_csv(DATASET_FILE)

    # Check whether dataset contains records
    if df.empty:

        print("Dataset is empty!")

        return None

    print("\nDataset Loaded Successfully!")

    return df


# ----------------------------------------------------
# 3. Display dataset information
# ----------------------------------------------------

def display_dataset_info(df):

    print("\n===================================")

    print(" DATASET INFORMATION ")

    print("===================================")

    # Display first five records
    print("\nFirst Five Records:")

    print(df.head())

    # Display number of rows and columns
    print("\nDataset Shape:")

    print(df.shape)

    # Display column names and data types
    print("\nDataset Information:")

    df.info()

    # Display statistical summary
    print("\nStatistical Summary:")

    print(df.describe())


# ----------------------------------------------------
# 4. Calculate statistical values
# ----------------------------------------------------

def calculate_statistics(df):

    print("\n===================================")

    print(" SYSTEM PERFORMANCE STATISTICS ")

    print("===================================")

    metrics = ["CPU", "Memory", "Disk"]

    for column in metrics:

        print(f"\n{column} Statistics")

        # Calculate average
        average = np.mean(df[column])

        # Calculate maximum
        maximum = np.max(df[column])

        # Calculate minimum
        minimum = np.min(df[column])

        # Calculate standard deviation
        std_deviation = np.std(df[column])

        print("Average:", round(average, 2), "%")

        print("Maximum:", round(maximum, 2), "%")

        print("Minimum:", round(minimum, 2), "%")

        print(
            "Standard Deviation:",
            round(std_deviation, 2)
        )


# ----------------------------------------------------
# 5. Check missing values
# ----------------------------------------------------

def check_missing_values(df):

    print("\n===================================")

    print(" MISSING VALUE ANALYSIS ")

    print("===================================")

    missing_values = df.isnull().sum()

    print(missing_values)

    total_missing = missing_values.sum()

    print("\nTotal Missing Values:", total_missing)


# ----------------------------------------------------
# 6. Correlation analysis
# ----------------------------------------------------

def analyze_correlation(df):

    print("\n===================================")

    print(" CORRELATION ANALYSIS ")

    print("===================================")

    metrics = ["CPU", "Memory", "Disk"]

    # Calculate correlation between metrics
    correlation = df[metrics].corr()

    print("\nCorrelation Matrix:")

    print(correlation)

    # Generate correlation heatmap
    plt.figure(figsize=(7, 5))

    plt.imshow(correlation, cmap="coolwarm", vmin=-1, vmax=1)

    plt.colorbar(label="Correlation")

    plt.xticks(
        range(len(metrics)),
        metrics
    )

    plt.yticks(
        range(len(metrics)),
        metrics
    )

    plt.title("Server Metrics Correlation")

    # Display correlation values
    for i in range(len(metrics)):

        for j in range(len(metrics)):

            plt.text(
                j,
                i,
                round(correlation.iloc[i, j], 2),
                ha="center",
                va="center"
            )

    plt.tight_layout()

    plt.savefig(
        os.path.join(REPORT_FOLDER, "correlation.png")
    )

    plt.close()


# ----------------------------------------------------
# 7. Generate CPU utilization graph
# ----------------------------------------------------

def generate_cpu_graph(df):

    plt.figure(figsize=(10, 5))

    plt.plot(
        df.index,
        df["CPU"],
        label="CPU Utilization"
    )

    plt.title("CPU Utilization Monitoring")

    plt.xlabel("Monitoring Record")

    plt.ylabel("CPU Usage (%)")

    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        os.path.join(REPORT_FOLDER, "cpu_usage.png")
    )

    plt.close()


# ----------------------------------------------------
# 8. Generate memory utilization graph
# ----------------------------------------------------

def generate_memory_graph(df):

    plt.figure(figsize=(10, 5))

    plt.plot(
        df.index,
        df["Memory"],
        label="Memory Utilization"
    )

    plt.title("Memory Utilization Monitoring")

    plt.xlabel("Monitoring Record")

    plt.ylabel("Memory Usage (%)")

    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        os.path.join(REPORT_FOLDER, "memory_usage.png")
    )

    plt.close()


# ----------------------------------------------------
# 9. Generate disk utilization graph
# ----------------------------------------------------

def generate_disk_graph(df):

    plt.figure(figsize=(10, 5))

    plt.plot(
        df.index,
        df["Disk"],
        label="Disk Utilization"
    )

    plt.title("Disk Utilization Monitoring")

    plt.xlabel("Monitoring Record")

    plt.ylabel("Disk Usage (%)")

    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        os.path.join(REPORT_FOLDER, "disk_usage.png")
    )

    plt.close()


# ----------------------------------------------------
# 10. Generate all reports
# ----------------------------------------------------

def generate_reports(df):

    # Create reports directory if not available
    os.makedirs(REPORT_FOLDER, exist_ok=True)

    print("\nGenerating Monitoring Reports...")

    generate_cpu_graph(df)

    generate_memory_graph(df)

    generate_disk_graph(df)

    analyze_correlation(df)

    print("\nAll Graphs Generated Successfully!")

    print("Check the reports folder.")


# ----------------------------------------------------
# 11. Main application
# ----------------------------------------------------

def main():

    print("\n===================================")

    print(" IT MONITORING DATA ANALYSIS ")

    print("===================================")

    # Load dataset
    df = load_dataset()

    if df is None:

        return

    # Convert numerical columns to numeric values
    metrics = ["CPU", "Memory", "Disk"]

    for column in metrics:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Remove rows where required metric data is missing
    df.dropna(
        subset=metrics,
        inplace=True
    )

    if df.empty:

        print("No valid monitoring records available.")

        return

    # Display dataset information
    display_dataset_info(df)

    # Calculate statistics
    calculate_statistics(df)

    # Check missing values
    check_missing_values(df)

    # Generate graphs and reports
    generate_reports(df)

    print("\n===================================")

    print(" DATA ANALYSIS COMPLETED ")

    print("===================================")


# ----------------------------------------------------
# 12. Program execution
# ----------------------------------------------------

if __name__ == "__main__":

    main()

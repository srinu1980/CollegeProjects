# Project configuration file

import os

# Base project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Data directory
DATA_DIR = os.path.join(BASE_DIR, "data")

# Cloud activity log file
LOG_FILE = os.path.join(DATA_DIR, "cloud_logs.json")

# Database file
DATABASE_FILE = os.path.join(DATA_DIR, "alerts.db")

# Machine Learning model location
MODEL_FILE = os.path.join(
    BASE_DIR,
    "models",
    "isolation_forest.pkl"
)

# Threat detection configuration

MAX_FAILED_LOGINS = 5

# Monitoring interval in seconds
MONITOR_INTERVAL = 5

# Security alert levels
THREAT_LEVELS = [
    "LOW",
    "MEDIUM",
    "HIGH",
    "CRITICAL"
]
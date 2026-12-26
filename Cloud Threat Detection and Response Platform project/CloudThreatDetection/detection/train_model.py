
# =====================================================
# PART 5 - MACHINE LEARNING MODEL TRAINING
# Algorithm: Isolation Forest
# =====================================================

import numpy as np
import pandas as pd
import joblib

from pathlib import Path

from sklearn.ensemble import IsolationForest
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


# =====================================================
# STEP 1: PROJECT PATH CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "models"

MODEL_FILE = MODEL_DIR / "isolation_forest.pkl"

MODEL_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# =====================================================
# STEP 2: DEFINE MACHINE LEARNING FEATURES
# =====================================================

FEATURES = [

    "event_hour",

    "is_failed",

    "is_admin_user",

    "is_sensitive_resource",

    "is_private_ip",

    "is_security_event"

]


# =====================================================
# STEP 3: GENERATE NORMAL CLOUD ACTIVITY DATA
# =====================================================

def generate_training_data(number_of_records=1000):

    # Fixed random seed for reproducibility
    np.random.seed(42)

    # Generate normal business-hour activity
    event_hours = np.random.choice(

        range(8, 21),

        size=number_of_records

    )

    # Most normal users are non-admin users
    admin_users = np.random.choice(

        [0, 1],

        size=number_of_records,

        p=[0.90, 0.10]

    )

    # Some legitimate activities access sensitive resources
    sensitive_resources = np.random.choice(

        [0, 1],

        size=number_of_records,

        p=[0.80, 0.20]

    )

    # Normal corporate cloud activity uses private IPs
    private_ips = np.ones(number_of_records)

    # Normal activities are successful
    failed_events = np.zeros(number_of_records)

    # No known security-event category in baseline
    security_events = np.zeros(number_of_records)

    # Combine features into DataFrame
    training_data = pd.DataFrame({

        "event_hour": event_hours,

        "is_failed": failed_events,

        "is_admin_user": admin_users,

        "is_sensitive_resource": sensitive_resources,

        "is_private_ip": private_ips,

        "is_security_event": security_events

    })

    return training_data


# =====================================================
# STEP 4: TRAIN ISOLATION FOREST MODEL
# =====================================================

def train_model():

    print("\nStarting ML Model Training...")

    # Generate baseline training data
    training_data = generate_training_data()

    # Select required features
    X_train = training_data[FEATURES]

    print("\nTraining Dataset Information")

    print("Total Records:", len(X_train))

    print("Features:", FEATURES)

    # Build ML pipeline
    model = Pipeline([

        (
            "scaler",
            StandardScaler()
        ),

        (
            "isolation_forest",

            IsolationForest(

                n_estimators=150,

                contamination=0.05,

                random_state=42,

                n_jobs=-1

            )
        )

    ])

    # Train the model
    model.fit(X_train)

    # Save trained model
    joblib.dump(model, MODEL_FILE)

    print("\nModel Training Completed Successfully!")

    print("Model saved at:", MODEL_FILE)

    # Display model information
    print("\nModel Configuration")

    print("Algorithm: Isolation Forest")

    print("Number of Trees: 150")

    print("Expected Outlier Fraction: 5%")


# =====================================================
# STEP 5: MAIN EXECUTION
# =====================================================

if __name__ == "__main__":

    train_model()

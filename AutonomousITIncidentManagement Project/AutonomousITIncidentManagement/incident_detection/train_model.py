
import pandas as pd
import os
import joblib

from sklearn.ensemble import IsolationForest


# ---------------------------------------------
# 1. Configuration
# ---------------------------------------------

TRAINING_FILE = "dataset/training_metrics.csv"

MODEL_FILE = "models/anomaly_model.pkl"

# Features used by the ML model
FEATURES = [
    "CPU",
    "Memory",
    "Disk",
    "Network_Sent_Rate_MBps",
    "Network_Received_Rate_MBps"
]


# ---------------------------------------------
# 2. Load training dataset
# ---------------------------------------------

def load_training_data():

    print("\nLoading training dataset...")

    df = pd.read_csv(TRAINING_FILE)

    print("Training records:", len(df))

    return df


# ---------------------------------------------
# 3. Train Isolation Forest model
# ---------------------------------------------

def train_model(df):

    print("\nTraining Isolation Forest model...")

    # Select only numerical monitoring features
    X = df[FEATURES]

    # Create Isolation Forest model
    model = IsolationForest(

        n_estimators=100,

        contamination=0.02,

        random_state=42

    )

    # Train model using normal server observations
    model.fit(X)

    print("Model training completed!")

    return model


# ---------------------------------------------
# 4. Save trained model
# ---------------------------------------------

def save_model(model):

    # Create models folder
    os.makedirs("models", exist_ok=True)

    # Save trained model
    joblib.dump(model, MODEL_FILE)

    print("\nModel saved successfully!")

    print("Model location:", MODEL_FILE)


# ---------------------------------------------
# 5. Main execution
# ---------------------------------------------

def main():

    df = load_training_data()

    # Train model
    model = train_model(df)

    # Save model
    save_model(model)


if __name__ == "__main__":

    main()

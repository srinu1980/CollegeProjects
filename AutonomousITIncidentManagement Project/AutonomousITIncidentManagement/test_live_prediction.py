from data_collection.live_monitor import collect_system_metrics
from incident_detection.predict_live import predict_live_anomaly

# Collect actual system metrics.
metrics = collect_system_metrics()

print("\nCollected Metrics:")
print(metrics)

# Predict anomaly.
result = predict_live_anomaly(metrics)

print("\nML Prediction:")
print(result)
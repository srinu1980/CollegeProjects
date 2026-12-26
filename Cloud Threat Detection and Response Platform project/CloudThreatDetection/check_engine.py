from detection.rule_engine import ThreatDetectionEngine

engine = ThreatDetectionEngine()

print("Class:", type(engine).__name__)

print(
    "analyze_event available:",
    hasattr(engine, "analyze_event")
)
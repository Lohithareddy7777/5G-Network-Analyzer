from sklearn.ensemble import IsolationForest
import pandas as pd

def detect_anomalies(df):
    model = IsolationForest(contamination=0.05, random_state=42)
    model.fit(df[["latency_ms", "jitter_ms", "throughput_mbps"]])

    df["anomaly"] = model.predict(df[["latency_ms", "jitter_ms", "throughput_mbps"]])

    anomalies = df[df["anomaly"] == -1]
    normal_points = df[df["anomaly"] == 1]

    accuracy = len(normal_points) / len(df) * 100

    return anomalies, accuracy

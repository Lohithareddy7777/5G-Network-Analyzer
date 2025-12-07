# This file calculates basic QoS metrics.
# I kept it simple because the goal is just to understand the data.

def get_qos_summary(df):
    results = {}

    results["average_latency"] = round(df["latency_ms"].mean(), 2)
    results["p95_latency"] = round(df["latency_ms"].quantile(0.95), 2)
    results["average_jitter"] = round(df["jitter_ms"].mean(), 2)
    results["average_throughput"] = round(df["throughput_mbps"].mean(), 2)
    results["average_packet_loss"] = round(df["packet_loss_percent"].mean(), 2)

    # Basic performance category (not real telecom standards)
    if results["p95_latency"] < 50:
        results["network_quality"] = "Excellent"
    elif results["p95_latency"] < 80:
        results["network_quality"] = "Good"
    else:
        results["network_quality"] = "Poor"

    return results

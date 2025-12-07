import pandas as pd
from simulate_data import create_dataset
from analyze_data import get_qos_summary
from visualize_data import plot_latency, plot_throughput, plot_jitter
from anomaly_detection import detect_anomalies
from realtime_plot import start_realtime_plot
import os

os.makedirs("data", exist_ok=True)

print("\n5G Network Data Analyzer\n")

df = create_dataset()
print("Dataset generated!\n")

while True:
    print("\nMENU:")
    print("1. Show QoS Summary")
    print("2. Generate Static Plots")
    print("3. Start Real-Time Monitoring")
    print("4. Run Anomaly Detection")
    print("5. Exit")

    choice = input("\nEnter choice: ")

    if choice == "1":
        summary = get_qos_summary(df)
        for k, v in summary.items():
            print(f"{k}: {v}")

    elif choice == "2":
        plot_latency(df)
        plot_throughput(df)
        plot_jitter(df)
        print("\nStatic plots saved.\n")

    elif choice == "3":
        print("\nStarting real-time 5G monitoring...\n")
        start_realtime_plot()

    elif choice == "4":
        anomalies, acc = detect_anomalies(df)
        print("\nAnomaly Detection Results:")
        print(f"Total anomalies detected: {len(anomalies)}")
        print(f"Network Accuracy: {acc:.2f}%")

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Try again.")

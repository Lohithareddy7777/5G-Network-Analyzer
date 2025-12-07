# This file creates simple line plots.
# Nothing advanced, just enough for visualization practice.

import matplotlib.pyplot as plt

def plot_latency(df):
    plt.plot(df["latency_ms"])
    plt.title("Latency Over Time")
    plt.xlabel("Sample Number")
    plt.ylabel("Latency (ms)")
    plt.savefig("latency_plot.png")
    plt.close()

def plot_throughput(df):
    plt.plot(df["throughput_mbps"], color="red")
    plt.title("Throughput Over Time")
    plt.xlabel("Sample Number")
    plt.ylabel("Throughput (Mbps)")
    plt.savefig("throughput_plot.png")
    plt.close()

def plot_jitter(df):
    plt.plot(df["jitter_ms"], color="green")
    plt.title("Jitter Over Time")
    plt.xlabel("Sample Number")
    plt.ylabel("Jitter (ms)")
    plt.savefig("jitter_plot.png")
    plt.close()

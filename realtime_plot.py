import matplotlib.pyplot as plt
import matplotlib.animation as animation
from realtime_simulator import stream_data

latency_values = []
jitter_values = []
throughput_values = []

def animate(i):
    global latency_values, jitter_values, throughput_values

    stream = next(data_gen)
    latency_values.append(stream["latency_ms"])
    jitter_values.append(stream["jitter_ms"])
    throughput_values.append(stream["throughput_mbps"])

    plt.cla()
    plt.plot(latency_values[-50:], label="Latency (ms)")
    plt.plot(jitter_values[-50:], label="Jitter (ms)")
    plt.plot(throughput_values[-50:], label="Throughput (Mbps)")
    plt.legend()
    plt.title("Real-Time 5G Network KPIs")

def start_realtime_plot():
    global data_gen
    data_gen = stream_data()

    fig = plt.figure()
    ani = animation.FuncAnimation(fig, animate, interval=1000)
    plt.show()

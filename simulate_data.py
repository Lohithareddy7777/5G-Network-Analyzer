# This file creates some fake 5G network data.
# I used numpy because it’s easy to generate random numbers.

import pandas as pd
import numpy as np

def create_dataset(rows=300):

    latency = np.random.normal(40, 12, rows).clip(5, 200)
    jitter = np.random.normal(6, 3, rows).clip(1, 20)
    throughput = np.random.normal(70, 20, rows).clip(5, 200)
    packet_loss = np.random.uniform(0, 2, rows)

    df = pd.DataFrame({
        "latency_ms": latency,
        "jitter_ms": jitter,
        "throughput_mbps": throughput,
        "packet_loss_percent": packet_loss
    })

    df.to_csv("data/network_data.csv", index=False)
    return df

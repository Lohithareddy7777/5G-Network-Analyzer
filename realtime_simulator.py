import numpy as np
import pandas as pd
import time

def stream_data():
    """Generator that yields one new network sample every second."""
    while True:
        sample = {
            "latency_ms": max(5, np.random.normal(40, 12)),
            "jitter_ms": max(1, np.random.normal(6, 3)),
            "throughput_mbps": max(5, np.random.normal(70, 20)),
            "packet_loss_percent": np.random.uniform(0, 2)
        }
        yield sample
        time.sleep(1)

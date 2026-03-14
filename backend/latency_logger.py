import time

start_time = time.time()

def log_latency():
    global start_time

    end_time = time.time()
    latency = end_time - start_time

    print(f"Total Request Latency: {latency:.2f} seconds")

    start_time = time.time()
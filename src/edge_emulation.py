import time
import os
import psutil
import torch
from transformers import pipeline

def profile_edge_emulation():
    print("==================================================")
    print("  GATEWAY EDGE EMULATION (SINGLE-THREADED ARM PROXY) ")
    print("==================================================")

    # 1. Restrict PyTorch to a single thread to emulate low-power ARM cores
    torch.set_num_threads(1)
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"

    print("[+] PyTorch CPU threads restricted to: 1")
    print("[+] Loading DistilBERT Model...")

    # 2. Load Model
    start_load = time.time()
    classifier = pipeline("zero-shot-classification", model="typeform/distilbert-base-uncased-mnli")
    load_time = time.time() - start_load

    sample_texts = [
        "Bleeding heavily from leg injury, need medical assist",
        "Two people trapped inside flooded basement",
        "Requesting clean drinking water and food near sector 4",
        "Is the evacuation center open tonight?",
        "Bridge near main highway is completely cracked"
    ]
    candidate_labels = ["Medical Emergency", "Food and Water Request", "General Info"]

    print(f"[+] Running single-threaded edge inference benchmark across {len(sample_texts)} samples...")

    latencies = []
    # Warmup run
    _ = classifier(sample_texts[0], candidate_labels)

    # 3. Measure Latencies
    for text in sample_texts:
        start_inf = time.time()
        _ = classifier(text, candidate_labels)
        latency = (time.time() - start_inf) * 1000  # ms
        latencies.append(latency)

    avg_latency = sum(latencies) / len(latencies)
    min_latency = min(latencies)
    max_latency = max(latencies)

    print("\n==================================================")
    print("     SUMMARY: LOW-POWER EDGE EMULATION RESULTS    ")
    print("==================================================")
    print(f"Target Environment        : Single-Threaded ARM Proxy (Raspberry Pi 4 / Pi 5)")
    print(f"Model Initialization Time : {load_time:.2f} s")
    print(f"Average Inference Latency : {avg_latency:.2f} ms")
    print(f"Min Inference Latency     : {min_latency:.2f} ms")
    print(f"Max Inference Latency     : {max_latency:.2f} ms")
    print("==================================================")

if __name__ == "__main__":
    profile_edge_emulation()
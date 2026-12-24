import time
import tracemalloc
import os
import psutil
from transformers import pipeline

def profile_gateway():
    print("==================================================")
    print("      GATEWAY EDGE MODEL PROFILER & METRICS       ")
    print("==================================================")
    
    # 1. Start Memory Tracking
    tracemalloc.start()
    process = psutil.Process(os.getpid())

    # Initial system state
    ram_before = process.memory_info().rss / (1024 * 1024)  # Convert bytes to MB
    
    print(f"[+] Initial Base Process RAM: {ram_before:.2f} MB")
    print("[+] Loading DistilBERT Zero-Shot Model into memory...")

    # 2. Measure Model Loading Overhead
    start_load = time.time()
    classifier = pipeline("zero-shot-classification", model="typeform/distilbert-base-uncased-mnli")
    load_time = time.time() - start_load

    ram_after_model = process.memory_info().rss / (1024 * 1024)  # Convert to MB
    model_ram_footprint = ram_after_model - ram_before

    print(f"[+] Model Loaded in: {load_time:.2f} seconds")
    print(f"[+] Post-Load Process RAM: {ram_after_model:.2f} MB")
    print(f"[+] Model Memory Footprint: {model_ram_footprint:.2f} MB")

    # 3. Warm-up and Single-Inference Profiling
    sample_text = "Bleeding heavily from leg injury, need medical assist"
    candidate_labels = ["Medical Emergency", "Food and Water Request", "General Info"]

    print("\n[+] Running single inference sample...")
    start_inf = time.time()
    result = classifier(sample_text, candidate_labels)
    inf_latency = (time.time() - start_inf) * 1000  # Convert to ms

    # Peak memory tracking via tracemalloc
    current_mem, peak_mem = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # 4. Output Formatted Summary for Research Report
    print("\n==================================================")
    print("         SUMMARY: GATEWAY EDGE PROFILING          ")
    print("==================================================")
    print(f"Model Initialization Time : {load_time:.2f} s")
    print(f"Base Memory Footprint     : {ram_before:.2f} MB")
    print(f"Model Memory Overhead    : {model_ram_footprint:.2f} MB")
    print(f"Total Resident RAM (RSS)  : {ram_after_model:.2f} MB")
    print(f"Peak Python Heap Allocated: {peak_mem / (1024 * 1024):.2f} MB")
    print(f"Single Inference Latency  : {inf_latency:.2f} ms")
    print("==================================================")

if __name__ == "__main__":
    profile_gateway()
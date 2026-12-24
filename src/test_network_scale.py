import asyncio
import json
import random
import time
import websockets

# Configuration
BRIDGE_URI = "ws://localhost:8765"  # Layer 2 Bridge Endpoint
TEST_DURATION_SEC = 30              # Duration per batch
NODE_COUNTS = [3, 10, 25, 50, 100]  # Scaling tiers

async def simulate_node(node_index: int, stop_event: asyncio.Event, metrics: dict):
    node_id = f"NODE_{node_index:03d}"
    seq = 0
    
    try:
        async with websockets.connect(BRIDGE_URI) as websocket:
            while not stop_event.is_set():
                seq += 1
                
                # Dynamic simulated sensor data
                payload = {
                    "node_id": node_id,
                    "seq": seq,
                    "temp": round(25.0 + random.uniform(-5, 10), 2),
                    "humidity": round(50.0 + random.uniform(-10, 10), 1),
                    "gas_raw": random.randint(200, 450),
                    "v_batt": round(random.uniform(3.5, 4.2), 2),
                    "risk_code": random.choice([0, 0, 1, 2]),
                    "timestamp": time.time()
                }
                
                send_start = time.time()
                await websocket.send(json.dumps(payload))
                metrics["sent"] += 1
                
                # Simulate packet transmission delay / duty cycle (e.g., 2s per node)
                await asyncio.sleep(2.0 + random.uniform(-0.2, 0.2))
                
    except Exception as e:
        metrics["errors"] += 1

async def run_scale_test(num_nodes: int):
    print(f"\n==================================================")
    print(f"   STARTING TEST: {num_nodes} SIMULATED MESH NODES")
    print(f"==================================================")
    
    stop_event = asyncio.Event()
    metrics = {"sent": 0, "errors": 0}
    start_time = time.time()
    
    # Spawn N concurrent virtual node tasks
    tasks = [
        asyncio.create_task(simulate_node(i + 1, stop_event, metrics))
        for i in range(num_nodes)
    ]
    
    # Run simulation for specified duration
    await asyncio.sleep(TEST_DURATION_SEC)
    
    # Stop all tasks
    stop_event.set()
    await asyncio.gather(*tasks, return_exceptions=True)
    
    elapsed = time.time() - start_time
    throughput = metrics["sent"] / elapsed
    loss_rate = (metrics["errors"] / (metrics["sent"] + metrics["errors"] + 1e-5)) * 100
    pdr = 100.0 - loss_rate
    
    print(f"Duration:                {elapsed:.2f} seconds")
    print(f"Total Packets Sent:      {metrics['sent']}")
    print(f"Failed Transmissions:    {metrics['errors']}")
    print(f"Throughput:              {throughput:.2f} pkts/sec")
    print(f"Packet Delivery Rate:    {pdr:.2f}%")
    
    return {
        "nodes": num_nodes,
        "throughput": round(throughput, 2),
        "pdr": round(pdr, 2),
        "errors": metrics["errors"]
    }

async def main():
    results = []
    for count in NODE_COUNTS:
        res = await run_scale_test(count)
        results.append(res)
        await asyncio.sleep(2)  # Cool-down delay between tests
        
    print("\n\n==================================================")
    print("           SCALABILITY SUMMARY TABLE             ")
    print("==================================================")
    print(f"{'Nodes':<10} | {'Throughput (pkts/s)':<22} | {'PDR (%)':<10}")
    print("-" * 50)
    for r in results:
        print(f"{r['nodes']:<10} | {r['throughput']:<22} | {r['pdr']:<10}")

if __name__ == "__main__":
    asyncio.run(main())
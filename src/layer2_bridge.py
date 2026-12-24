import asyncio
import json
import random
import time
import websockets

print("======================================================")
print("  LAYER 2: MESH NETWORK CHANNEL PHYSICS & BRIDGE     ")
print("======================================================")

CONNECTED_CLIENTS = set()

# Pre-defined mock nodes if hardware sends generic data
NODES = ["NODE_01", "NODE_02", "NODE_03"]
seq_counters = {"NODE_01": 0, "NODE_02": 0, "NODE_03": 0}

async def register(websocket):
    CONNECTED_CLIENTS.add(websocket)
    print(f"[Layer 2] Dashboard/Layer3 connected. Total connections: {len(CONNECTED_CLIENTS)}")
    try:
        await websocket.wait_closed()
    finally:
        CONNECTED_CLIENTS.remove(websocket)
        print(f"[Layer 2] Connection closed. Remaining connections: {len(CONNECTED_CLIENTS)}")

async def broadcast(message):
    if CONNECTED_CLIENTS:
        await asyncio.gather(*[client.send(message) for client in CONNECTED_CLIENTS])

def generate_mesh_physics():
    """Simulates Layer 2 RF channel physics metrics."""
    return {
        "rssi_dbm": round(random.uniform(-135.0, -85.0), 2),
        "snr_db": round(random.uniform(-15.0, 10.0), 2),
        "pdr_percent": round(random.uniform(85.0, 99.9), 1),
        "packet_status": "DELIVERED",
        "airtime_ms": round(random.uniform(45.0, 75.0), 1)
    }

async def simulate_multi_node_traffic():
    """Generates periodic multi-node telemetry traffic (NODE_01, NODE_02, NODE_03)."""
    while True:
        await asyncio.sleep(2) # Sends telemetry every 2 seconds

        # Rotate through or randomly select nodes
        node_id = random.choice(NODES)
        seq_counters[node_id] += 1

        payload = {
            "telemetry": {
                "node_id": node_id,
                "seq": seq_counters[node_id],
                "temp": round(random.uniform(24.0, 32.0), 1),
                "humidity": round(random.uniform(35.0, 60.0), 1),
                "gas_raw": random.randint(200, 450),
                "v_batt": round(random.uniform(3.6, 4.2), 2),
                "risk_code": random.choice([0, 0, 0, 1, 2]) # 0 = Normal, 1 = Moderate, 2 = High
            },
            "mesh_physics": generate_mesh_physics()
        }

        packet_json = json.dumps(payload)
        print(f"[Layer 2 Tx] Frame from {node_id} (Seq #{seq_counters[node_id]}) -> Broadcasting...")
        await broadcast(packet_json)

async def main():
    # Start WebSocket Server for Layer 3 / UI listeners
    server = await websockets.serve(register, "localhost", 8765)
    print("[Layer 2] Websocket Server running on ws://localhost:8765")
    await simulate_multi_node_traffic()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[Layer 2] Server stopped.")
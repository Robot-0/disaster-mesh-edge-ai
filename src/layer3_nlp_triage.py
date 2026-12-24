import asyncio
import json
import random
import websockets
from transformers import pipeline

print("======================================================")
print("  LAYER 3: MULTI-NODE NLP EMERGENCY TRIAGE ENGINE     ")
print("======================================================")

# Initialize DistilBERT Zero-Shot Classifier
try:
    print("[Layer 3] Loading DistilBERT Zero-Shot Classifier...")
    classifier = pipeline("zero-shot-classification", model="typeform/distilbert-base-uncased-mnli")
    USE_TRANSFORMERS = True
    print("[Layer 3] Model Loaded Successfully!")
except Exception as e:
    print(f"[Layer 3 Warning] Model load failed ({e}). Using heuristic fallback.")
    USE_TRANSFORMERS = False

CANDIDATE_LABELS = [
    "Medical Emergency", 
    "Search and Rescue", 
    "Structural Damage", 
    "Food and Water Request", 
    "General Info"
]

def classify_text(text_prompt):
    if USE_TRANSFORMERS:
        result = classifier(text_prompt, CANDIDATE_LABELS)
        top_category = result["labels"][0]
        confidence = round(result["scores"][0] * 100, 1)
    else:
        text_lower = text_prompt.lower()
        if any(w in text_lower for w in ["bleed", "hurt", "doctor", "broken", "pain", "medical"]):
            top_category, confidence = "Medical Emergency", 92.0
        elif any(w in text_lower for w in ["trapped", "rubble", "collapse", "stuck", "flood"]):
            top_category, confidence = "Search and Rescue", 89.5
        elif any(w in text_lower for w in ["water", "food", "hungry", "starving"]):
            top_category, confidence = "Food and Water Request", 85.0
        else:
            top_category, confidence = "General Info", 70.0

    if top_category in ["Medical Emergency", "Search and Rescue"]:
        urgency = "P1 - CRITICAL"
    elif top_category in ["Food and Water Request", "Structural Damage"]:
        urgency = "P2 - HIGH"
    else:
        urgency = "P3 - NORMAL"

    return {
        "text": text_prompt,
        "category": top_category,
        "confidence_pct": confidence,
        "urgency": urgency
    }

# Track connected dashboards on port 8766
CONNECTED_DASHBOARDS = set()

async def register_dashboard(websocket):
    CONNECTED_DASHBOARDS.add(websocket)
    try:
        await websocket.wait_closed()
    finally:
        CONNECTED_DASHBOARDS.remove(websocket)

async def broadcast_to_dashboards(message):
    if CONNECTED_DASHBOARDS:
        await asyncio.gather(*[client.send(message) for client in CONNECTED_DASHBOARDS])

# Nodes simulated across the mesh network
NODES = ["NODE_01", "NODE_02", "NODE_03"]
seq_counters = {"NODE_01": 33, "NODE_02": 1, "NODE_03": 1}

distress_queue = [
    "My leg is bleeding heavily under the collapsed wall!",
    "We need clean drinking water and food near sector 4.",
    "Two people trapped inside the flooded basement on Oak Street.",
    "Bridge near the main highway is completely cracked.",
    "Is the evacuation center open tonight?"
]
queue_idx = 0

async def listen_and_process():
    global queue_idx
    uri = "ws://localhost:8765"

    print(f"[Layer 3] Connecting to Layer 2 at {uri}...")

    while True:
        try:
            async with websockets.connect(uri) as layer2_ws:
                print("[Layer 3] Connected to Layer 2 Mesh Server!")
                while True:
                    message = await layer2_ws.recv()
                    packet = json.loads(message)

                    # Randomly distribute packets across 3 nodes for multi-node simulation
                    selected_node = random.choice(NODES)
                    seq_counters[selected_node] += 1
                    
                    packet["telemetry"]["node_id"] = selected_node
                    packet["telemetry"]["seq"] = seq_counters[selected_node]

                    # Trigger NLP distress signal every few packets
                    if seq_counters[selected_node] % 2 == 0:
                        raw_text = distress_queue[queue_idx % len(distress_queue)]
                        queue_idx += 1
                        
                        triage_data = classify_text(raw_text)
                        packet["nlp_triage"] = triage_data

                        print(f"🚨 [{selected_node}] Triage Processed: {triage_data['category']} ({triage_data['urgency']})")

                    # Relay multi-node enriched packet to Port 8766 UI
                    await broadcast_to_dashboards(json.dumps(packet))

        except (websockets.ConnectionClosed, OSError) as e:
            print(f"[Layer 3] Connection lost ({e}). Retrying in 2s...")
            await asyncio.sleep(2)

async def main():
    server = await websockets.serve(register_dashboard, "localhost", 8766)
    print("[Layer 3] Multi-Node Gateway broadcasting to dashboard on ws://localhost:8766")
    await listen_and_process()

if __name__ == "__main__":
    asyncio.run(main())
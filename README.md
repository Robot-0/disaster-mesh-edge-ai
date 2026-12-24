# Disaster Mesh Edge AI

Three-layer edge AI architecture combining ESP32/LoRa mesh telemetry (Layer 1), a WebSocket gateway bridge (Layer 2), and DistilBERT + SHAP NLP emergency triage (Layer 3).

## Repository Structure
- `firmware/` — ESP32/LoRa Wokwi simulation (`layer1_wokwi/`) and hardware-in-the-loop (`layer1_hil/`) sketches.
- `src/` — Analysis, bridge, NLP triage, and emulation scripts:
  - `src/layer1/` — Canonical Layer 1 telemetry & parameter sweep analysis (`l1_analysis.py`).
  - `src/layer2/` — WebSocket bridge (`layer2_bridge.py`) and network scaling scripts (`l2_scaling_scan.py`, `test_network_scale.py`).
  - `src/layer3/` — DistilBERT triage, benchmarking, and SHAP explainability (`layer3_nlp_triage.py`, `benchmark_nlp.py`, `l3_analysis_suite.py`).
  - `src/gateway_and_emulation/` — Edge emulation (`edge_emulation.py`), gateway profiling (`profile_gateway.py`), and local dashboard (`index.html`).
- `data/` — Raw telemetry logs (`data/raw/layer1_telemetry_logs.csv`) and dataset provenance notes (`data/README.md`).
- `results/figures/` — Generated evaluation plots (`layer1_*.png`, `layer2_*.png`, `layer3_*.png`).
- `legacy/` — Archived early scripts (`layer1correlation.py`, superseded by `src/layer1/l1_analysis.py`).

## Environment Setup
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

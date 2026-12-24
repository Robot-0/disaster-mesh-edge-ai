# Dataset Documentation

## Inventory
- **`data/raw/layer1_telemetry_logs.csv`**: Layer 1 ESP32/LoRa mesh telemetry records used by `src/layer1/l1_analysis.py` to generate packet delivery, signal quality, and parameter sweep figures in `results/figures/`.

## Provenance & Collection Method
- **Origin**: Generated via controlled Layer 1 firmware runs (`firmware/layer1_wokwi/` Wokwi simulation and/or `firmware/layer1_hil/` ESP32 hardware-in-the-loop bench tests—*retain whichever applies to your logged run*).
- **Synthetic vs. Field Status**: Telemetry packets reflect experimental/emulated disaster-mesh testbed trials rather than live public emergency traffic.

## Schema & Units
Update the column descriptions below if your CSV headers differ slightly:
- `timestamp` — Elapsed simulation/capture time (ms or s)
- `node_id` — Logical mesh node identifier (`node_01`, `node_02`, etc.)
- `spreading_factor` / `sf` — LoRa spreading factor (SF7–SF12)
- `rssi` — Received Signal Strength Indicator (dBm)
- `snr` — Signal-to-Noise Ratio (dB)
- `latency_ms` — End-to-end or hop transmission latency (ms)
- `packet_status` / `pdr` — Delivery outcome (`1`/`0` or packet delivery ratio)

## Data Governance & Privacy
- **No PII or Secrets**: Contains zero personally identifiable information, real emergency victim messages, GPS coordinates of private residences, or network credentials.
- **External NLP Inputs**: Layer 3 evaluation prompts (`src/layer3/`) are synthetic/benchmark disaster triage strings; pretrained weights (`distilbert-base-uncased`) are fetched at runtime from Hugging Face Hub rather than bundled in `data/`.

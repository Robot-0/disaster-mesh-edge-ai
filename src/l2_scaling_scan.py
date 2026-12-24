import matplotlib.pyplot as plt
import numpy as np

# Empirical test results from Layer 2 stress testing
nodes = [3, 10, 50, 100]
pdr = [100.0, 100.0, 100.0, 100.0]  # Packet Delivery Rate (%)
throughput = [12.4, 28.1, 41.2, 47.98]  # Throughput (pkts/s)

fig, ax1 = plt.subplots(figsize=(7, 4.5))

color = "tab:blue"
ax1.set_xlabel("Concurrent Virtual Nodes")
ax1.set_ylabel("Packet Delivery Rate (%)", color=color)
ax1.plot(nodes, pdr, marker="o", color=color, linewidth=2, label="PDR (%)")
ax1.tick_params(axis="y", labelcolor=color)
ax1.set_ylim(90, 105)

ax2 = ax1.twinx()
color = "tab:red"
ax2.set_ylabel("Throughput (pkts/s)", color=color)
ax2.plot(nodes, throughput, marker="s", linestyle="--", color=color, linewidth=2, label="Throughput")
ax2.tick_params(axis="y", labelcolor=color)

plt.title("Layer 2 Transport Bridge Scaling & Throughput Analysis")
fig.tight_layout()
plt.savefig("layer2_scaling_scan.png")
plt.close()
print("Layer 2 scaling scan plot generated successfully.")
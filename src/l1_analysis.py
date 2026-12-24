import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Read CSV cleanly, skipping bad lines if present
df = pd.read_csv("layer1_telemetry_logs.csv")

# Ensure column names are stripped of whitespace
df.columns = df.columns.str.strip()

# Convert relevant columns to numeric float values (forces any leftover text to NaN and drops them)
cols_to_convert = ["temperature", "temp", "humidity", "hum", "gas_raw", "v_batt", "exec_us", "free_heap"]
for col in df.columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')

df = df.dropna()

# Standardize column naming if 'temp' or 'hum' was used in header
if "temp" in df.columns and "temperature" not in df.columns:
    df.rename(columns={"temp": "temperature"}, inplace=True)
if "hum" in df.columns and "humidity" not in df.columns:
    df.rename(columns={"hum": "humidity"}, inplace=True)

# 1. Multi-Sensor Correlation Heatmap
plt.figure(figsize=(6, 5))
corr = df[["temperature", "humidity", "gas_raw", "v_batt"]].corr(method="pearson")
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1, fmt=".2f")
plt.title("Layer 1 Multi-Sensor Telemetry Correlation Matrix")
plt.tight_layout()
plt.savefig("layer1_correlation_matrix.png")
plt.close()

# 2. Parameter Sweep Plot
fig, ax1 = plt.subplots(figsize=(7, 4))
ax1.plot(df["seq"], df["exec_us"], color="crimson", label="Execution Time (µs)")
ax1.set_xlabel("Sequence Number")
ax1.set_ylabel("Execution Time (µs)", color="crimson")
ax1.axhline(161, color="black", linestyle="--", label="Target Overhead (~161 µs)")

ax2 = ax1.twinx()
ax2.plot(df["seq"], (df["free_heap"] / 327680.0) * 100, color="navy", label="Free SRAM (%)")
ax2.set_ylabel("Dynamic SRAM Headroom (%)", color="navy")

plt.title("Layer 1 Hardware Overhead & Memory Headroom Sweep")
fig.tight_layout()
plt.savefig("layer1_parameter_sweep.png")
plt.close()

print("Layer 1 analysis completed successfully! Plots saved.")  
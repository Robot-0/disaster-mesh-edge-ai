import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load telemetry log exported from ESP32 serial
df_l1 = pd.read_csv("layer1_telemetry_logs.csv")
corr_matrix = df_l1[['temperature', 'humidity', 'gas_raw', 'v_batt']].corr(method='pearson')

plt.figure(figsize=(6, 5))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title("Layer 1 Multi-Sensor Telemetry Correlation Matrix")
plt.savefig("layer1_correlation_matrix.png")
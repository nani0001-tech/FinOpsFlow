import duckdb
import pandas as pd
from pathlib import Path
from sklearn.ensemble import IsolationForest

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "processed" / "daily_cloud_spend.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "cost_anomalies.csv"

# Load daily spending data
df = pd.read_csv(INPUT_PATH)

# Prepare model input
X = df[["daily_total_cost"]]

# Train Isolation Forest
model = IsolationForest(
    n_estimators=100,
    contamination=0.03,
    random_state=42
)

df["anomaly_label"] = model.fit_predict(X)
df["anomaly_score"] = model.decision_function(X)

# Identify unusual spending days
df["status"] = df["anomaly_label"].map({
    1: "Normal",
    -1: "Anomaly"
})

# Keep only unusually high spending anomalies
median_cost = df["daily_total_cost"].median()

anomalies = df[
    (df["anomaly_label"] == -1) &
    (df["daily_total_cost"] > median_cost)
].copy()

anomalies = anomalies.sort_values(
    "daily_total_cost",
    ascending=False
)

# Save results
anomalies.to_csv(OUTPUT_PATH, index=False)

print("Cloud cost anomaly detection completed!")
print("Total days analyzed:", len(df))
print("Detected high-cost anomalies:", len(anomalies))
print("Saved to:", OUTPUT_PATH)

print("\nTop detected anomalies:")
print(anomalies.to_string(index=False))
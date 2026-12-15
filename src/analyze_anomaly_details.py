import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "processed" / "daily_cloud_spend.csv"
ANOMALY_PATH = BASE_DIR / "data" / "processed" / "cost_anomalies.csv"

df = pd.read_csv(INPUT_PATH)
anomalies = pd.read_csv(ANOMALY_PATH)

average_cost = df["daily_total_cost"].mean()
median_cost = df["daily_total_cost"].median()

print("Normal Spending Baseline")
print("------------------------")
print(f"Average daily cost: {average_cost:.2f}")
print(f"Median daily cost: {median_cost:.2f}")

anomalies["deviation_from_average_pct"] = (
    (anomalies["daily_total_cost"] - average_cost)
    / average_cost * 100
)

print("\nAnomaly Details")
print("---------------")
print(
    anomalies[
        ["usage_date", "daily_total_cost", "deviation_from_average_pct"]
    ].to_string(index=False)
)
import pandas as pd

df = pd.read_csv("data/raw/cloud_cost_usage.csv")

df["calculated_cost"] = df["usage_amount"] * df["unit_cost"]
df["difference"] = (df["cost"] - df["calculated_cost"]).abs()

mismatches = df[df["difference"] > 0.01]

report = pd.DataFrame({
    "total_records": df.groupby("service").size(),
    "mismatches": mismatches.groupby("service").size()
}).fillna(0)

report["mismatches"] = report["mismatches"].astype(int)

report["mismatch_percentage"] = (
    report["mismatches"] / report["total_records"] * 100
).round(2)

report.to_csv("data/processed/data_quality_report.csv")

print("Data quality report saved successfully!")
print(report)
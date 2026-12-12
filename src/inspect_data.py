import pandas as pd

# Load the raw cloud cost dataset
file_path = "data/raw/cloud_cost_usage.csv"

df = pd.read_csv(file_path)

print("FINOPSFLOW - DATASET INSPECTION")
print("-" * 40)

print("Total rows:", len(df))
print("Total columns:", len(df.columns))

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nFirst 5 records:")
print(df.head())




print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nServices available:")
print(df["service"].unique())



print("\nMissing instance_type by service:")
print(
    df[df["instance_type"].isnull()]
    .groupby("service")
    .size()
    .sort_values(ascending=False)
)



df["calculated_cost"] = df["usage_amount"] * df["unit_cost"]

df["difference"] = (
    df["cost"] - df["calculated_cost"]
).abs()

print("\nBilling calculation validation:")
print("Mismatched records:", (df["difference"] > 0.01).sum())
print("Maximum difference:", df["difference"].max())



mismatches = df[df["difference"] > 0.01]

print("\nFirst 10 mismatched billing records:")
print(
    mismatches[
        ["usage_amount", "unit_cost", "cost",
         "calculated_cost", "difference"]
    ].head(10).to_string(index=False)
)



print("\nBilling mismatches by service:")

print(
    mismatches.groupby("service")
    .size()
    .sort_values(ascending=False)
)


service_analysis = pd.DataFrame({
    "total_records": df.groupby("service").size(),
    "mismatches": mismatches.groupby("service").size()
}).fillna(0)

service_analysis["mismatches"] = (
    service_analysis["mismatches"].astype(int)
)

service_analysis["mismatch_percentage"] = (
    service_analysis["mismatches"]
    / service_analysis["total_records"] * 100
).round(2)

print("\nService-wise billing mismatch analysis:")
print(service_analysis)

import pandas as pd
from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "raw" / "cloud_cost_usage.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "cloud_cost.parquet"

# Read raw CSV data
df = pd.read_csv(INPUT_FILE)

# Convert CSV to Parquet without changing values
df.to_parquet(OUTPUT_FILE, index=False)

print("CSV to Parquet conversion completed!")
print(f"Total rows: {len(df)}")
print(f"Parquet file saved at: {OUTPUT_FILE}")

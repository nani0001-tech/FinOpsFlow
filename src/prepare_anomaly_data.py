import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "daily_cloud_spend.csv"

con = duckdb.connect(str(DB_PATH), read_only=True)

query = """
SELECT
    CAST(date AS DATE) AS usage_date,
    ROUND(SUM(cost), 2) AS daily_total_cost
FROM cloud_costs
GROUP BY CAST(date AS DATE)
ORDER BY usage_date
"""

df = con.execute(query).df()
con.close()

df.to_csv(OUTPUT_PATH, index=False)

print("Daily cloud spending data prepared!")
print("Total days:", len(df))
print("Saved to:", OUTPUT_PATH)
print(df.head(5).to_string(index=False))
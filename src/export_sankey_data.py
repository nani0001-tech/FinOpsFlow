import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "sankey_cost_flow.csv"

con = duckdb.connect(str(DB_PATH), read_only=True)

df = con.execute("""
    SELECT source, target, ROUND(value, 2) AS value
    FROM sankey_cost_flow
    ORDER BY source, target
""").df()

df.to_csv(OUTPUT_PATH, index=False)

print("Sankey data exported successfully!")
print("Total flow records:", len(df))
print("Total cloud spend:", round(
    df[df["source"] == "Total Cloud Spend"]["value"].sum(), 2
))
print("Saved to:", OUTPUT_PATH)

con.close()
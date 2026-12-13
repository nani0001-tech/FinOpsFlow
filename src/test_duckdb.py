
import duckdb
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"
PARQUET_PATH = BASE_DIR / "data" / "processed" / "cloud_cost.parquet"

# Connect to a persistent DuckDB database
con = duckdb.connect(str(DB_PATH))

# Create a reusable view from the Parquet file
con.execute(f"""
    CREATE OR REPLACE VIEW cloud_costs AS
    SELECT *
    FROM read_parquet('{PARQUET_PATH.as_posix()}')
""")

# Verify the view
count = con.execute(
    "SELECT COUNT(*) FROM cloud_costs"
).fetchone()[0]

print("FinOpsFlow DuckDB database created!")
print("Records available:", count)
print("Database location:", DB_PATH)

con.close()

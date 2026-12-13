
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"

# Reopen the existing database
con = duckdb.connect(str(DB_PATH))

# Query the previously created view
result = con.execute("""
    SELECT
        COUNT(*) AS total_records,
        COUNT(DISTINCT service) AS total_services,
        ROUND(SUM(cost), 2) AS total_cloud_cost
    FROM cloud_costs
""").fetchone()

print("Database verification successful!")
print("Total records:", result[0])
print("Total services:", result[1])
print("Total cloud cost:", result[2])

con.close()

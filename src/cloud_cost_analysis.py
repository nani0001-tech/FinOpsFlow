
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"

con = duckdb.connect(str(DB_PATH))

# 1. Monthly cloud cost
print("\n--- Monthly Cloud Cost ---")
monthly = con.execute("""
    SELECT month, ROUND(SUM(cost), 2) AS total_cost
    FROM cloud_costs
    GROUP BY month
    ORDER BY month
""").df()
print(monthly.to_string(index=False))

# 2. Cost by team
print("\n--- Cloud Cost by Team ---")
teams = con.execute("""
    SELECT team, ROUND(SUM(cost), 2) AS total_cost
    FROM cloud_costs
    GROUP BY team
    ORDER BY total_cost DESC
""").df()
print(teams.to_string(index=False))

# 3. Cost by region
print("\n--- Cloud Cost by Region ---")
regions = con.execute("""
    SELECT region, ROUND(SUM(cost), 2) AS total_cost
    FROM cloud_costs
    GROUP BY region
    ORDER BY total_cost DESC
""").df()
print(regions.to_string(index=False))

con.close()


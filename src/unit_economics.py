
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"

con = duckdb.connect(str(DB_PATH))

# Create a reusable Unit Economics view
con.execute("""
    CREATE OR REPLACE VIEW unit_economics AS
    SELECT
        c.team,
        ROUND(SUM(c.cost), 2) AS total_cloud_cost,
        SUM(u.dau) AS total_dau,
        SUM(u.api_calls) AS total_api_calls,

        ROUND(
            SUM(c.cost) / NULLIF(SUM(u.dau), 0), 4
        ) AS cost_per_active_user_day,

        ROUND(
            SUM(c.cost) / NULLIF(SUM(u.api_calls), 0), 6
        ) AS cost_per_api_call

    FROM cloud_costs c
    INNER JOIN daily_usage u
        ON CAST(c.date AS DATE) = CAST(u.date AS DATE)
        AND c.team = u.team

    GROUP BY c.team
""")

# Display saved view
result = con.execute("""
    SELECT *
    FROM unit_economics
    ORDER BY total_cloud_cost DESC
""").df()

print("\nUnit Economics view created successfully!")
print(result.to_string(index=False))

con.close()

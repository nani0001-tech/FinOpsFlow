
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"

con = duckdb.connect(str(DB_PATH))

query = """
    SELECT
        CAST(c.date AS DATE) AS date,
        c.team,
        ROUND(SUM(c.cost), 2) AS cloud_cost,
        u.dau,
        u.api_calls
    FROM cloud_costs c
    INNER JOIN daily_usage u
        ON CAST(c.date AS DATE) = CAST(u.date AS DATE)
        AND c.team = u.team
    GROUP BY c.date, c.team, u.dau, u.api_calls
    ORDER BY date, c.team
    LIMIT 10
"""

result = con.execute(query).df()

print("Cloud Cost + User Activity:")
print(result.to_string(index=False))

con.close()


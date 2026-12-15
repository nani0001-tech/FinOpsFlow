import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"

con = duckdb.connect(str(DB_PATH), read_only=True)

query = """
SELECT
    'Cloud Costs' AS dataset,
    MIN(CAST(date AS DATE)) AS start_date,
    MAX(CAST(date AS DATE)) AS end_date
FROM cloud_costs

UNION ALL

SELECT
    'DAU Usage',
    MIN(CAST(date AS DATE)),
    MAX(CAST(date AS DATE))
FROM daily_usage
"""

print(con.execute(query).df().to_string(index=False))

con.close()

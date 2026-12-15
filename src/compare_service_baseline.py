import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"
ANOMALY_PATH = BASE_DIR / "data" / "processed" / "cost_anomalies.csv"

con = duckdb.connect(str(DB_PATH), read_only=True)

con.execute(f"""
    CREATE TEMP TABLE anomaly_dates AS
    SELECT CAST(usage_date AS DATE) AS usage_date
    FROM read_csv_auto('{ANOMALY_PATH.as_posix()}')
""")

query = """
WITH daily_service AS (
    SELECT
        CAST(date AS DATE) AS usage_date,
        service,
        SUM(cost) AS daily_cost
    FROM cloud_costs
    GROUP BY 1, 2
)
SELECT
    service,
    ROUND(AVG(daily_cost), 2) AS average_daily_cost,
    ROUND(AVG(daily_cost) FILTER (
        WHERE usage_date IN (
            SELECT usage_date FROM anomaly_dates
        )
    ), 2) AS anomaly_day_average
FROM daily_service
GROUP BY service
ORDER BY anomaly_day_average DESC
"""

print(con.execute(query).df().to_string(index=False))
con.close()

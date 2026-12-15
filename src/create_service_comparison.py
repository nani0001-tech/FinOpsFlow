import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"
ANOMALY_PATH = BASE_DIR / "data" / "processed" / "cost_anomalies.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "service_anomaly_report.csv"

con = duckdb.connect(str(DB_PATH), read_only=True)

query = f"""
WITH anomaly_dates AS (
    SELECT CAST(usage_date AS DATE) AS usage_date
    FROM read_csv_auto('{ANOMALY_PATH.as_posix()}')
),
daily_service AS (
    SELECT
        CAST(date AS DATE) AS usage_date,
        service,
        SUM(cost) AS daily_cost
    FROM cloud_costs
    GROUP BY 1, 2
),
comparison AS (
    SELECT
        service,
        AVG(daily_cost) AS normal_average,
        AVG(daily_cost) FILTER (
            WHERE usage_date IN (SELECT usage_date FROM anomaly_dates)
        ) AS anomaly_average
    FROM daily_service
    GROUP BY service
)
SELECT
    service,
    ROUND(normal_average, 2) AS normal_average,
    ROUND(anomaly_average, 2) AS anomaly_average,
    ROUND(
        (anomaly_average - normal_average)
        / NULLIF(normal_average, 0) * 100,
        2
    ) AS increase_percentage
FROM comparison
ORDER BY increase_percentage DESC
"""

df = con.execute(query).df()
df.to_csv(OUTPUT_PATH, index=False)

print("Service anomaly report created!")
print(df.to_string(index=False))
print("Saved to:", OUTPUT_PATH)

con.close()
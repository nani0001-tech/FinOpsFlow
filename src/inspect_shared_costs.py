import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"

con = duckdb.connect(str(DB_PATH), read_only=True)

query = """
WITH team_usage AS (
    SELECT
        service,
        team,
        SUM(usage_amount) AS total_usage,
        SUM(cost) AS total_cost
    FROM cloud_costs
    WHERE service IN ('EBS', 'EC2', 'S3', 'CloudFront', 'Lambda')
    GROUP BY service, team
),

allocation AS (
    SELECT
        service,
        team,
        total_usage,
        total_cost,
        SUM(total_usage) OVER (
            PARTITION BY service
        ) AS service_total_usage,
        SUM(total_cost) OVER (
            PARTITION BY service
        ) AS service_total_cost
    FROM team_usage
)

SELECT
    service,
    team,
    ROUND(total_usage, 2) AS team_usage,
    ROUND(
        total_usage / NULLIF(service_total_usage, 0) * 100,
        2
    ) AS allocation_percentage,
    ROUND(
        service_total_cost *
        total_usage / NULLIF(service_total_usage, 0),
        2
    ) AS allocated_cost
FROM allocation
ORDER BY service, allocated_cost DESC
"""

result = con.execute(query).df()

print("\nShared Infrastructure Analysis")
print(result.to_string(index=False))

con.close()
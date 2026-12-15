import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"

con = duckdb.connect(str(DB_PATH))

con.execute("""
CREATE OR REPLACE TABLE shared_cost_allocation AS

WITH team_usage AS (
    SELECT
        service,
        team,
        SUM(usage_amount) AS total_usage,
        SUM(cost) AS team_cost
    FROM cloud_costs
    WHERE service IN ('EBS', 'EC2', 'S3', 'CloudFront', 'Lambda')
    GROUP BY service, team
),

allocation AS (
    SELECT
        service,
        team,
        total_usage,
        SUM(total_usage) OVER (
            PARTITION BY service
        ) AS service_total_usage,
        SUM(team_cost) OVER (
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
""")

print("Shared cost allocation table created successfully!")

con.close()
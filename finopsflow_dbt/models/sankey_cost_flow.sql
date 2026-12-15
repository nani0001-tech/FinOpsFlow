WITH non_shared_costs AS (
    SELECT
        team,
        service,
        SUM(cost) AS service_cost
    FROM {{ source('finopsflow', 'cloud_costs') }}
    WHERE service NOT IN (
        'EBS', 'EC2', 'S3', 'CloudFront', 'Lambda'
    )
    GROUP BY team, service
),

shared_costs AS (
    SELECT
        team,
        service,
        SUM(allocated_cost) AS service_cost
    FROM {{ ref('daily_shared_cost_allocation') }}
    GROUP BY team, service
),

combined_costs AS (
    SELECT * FROM non_shared_costs
    UNION ALL
    SELECT * FROM shared_costs
),

team_service_costs AS (
    SELECT
        team,
        service,
        SUM(service_cost) AS service_cost
    FROM combined_costs
    GROUP BY team, service
),

team_totals AS (
    SELECT
        team,
        SUM(service_cost) AS total_cost
    FROM team_service_costs
    GROUP BY team
),

total_spend AS (
    SELECT SUM(total_cost) AS total_cost
    FROM team_totals
),

spend_to_team AS (
    SELECT
        'Total Cloud Spend' AS source,
        team AS target,
        total_cost AS value
    FROM team_totals
),

team_to_service AS (
    SELECT
        team AS source,
        service AS target,
        service_cost AS value
    FROM team_service_costs
)

SELECT * FROM spend_to_team

UNION ALL

SELECT * FROM team_to_service
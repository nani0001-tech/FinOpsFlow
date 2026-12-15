WITH daily_service_team AS (
    SELECT
        CAST(date AS DATE) AS usage_date,
        service,
        team,
        SUM(usage_amount) AS team_usage,
        SUM(cost) AS team_cost
    FROM {{ source('finopsflow', 'cloud_costs') }}
    WHERE service IN ('EBS', 'EC2', 'S3', 'CloudFront', 'Lambda')
    GROUP BY
        CAST(date AS DATE),
        service,
        team
),

daily_allocation AS (
    SELECT
        usage_date,
        service,
        team,
        team_usage,
        SUM(team_usage) OVER (
            PARTITION BY usage_date, service
        ) AS daily_service_usage,
        SUM(team_cost) OVER (
            PARTITION BY usage_date, service
        ) AS daily_service_cost
    FROM daily_service_team
)

SELECT
    usage_date,
    service,
    team,
    ROUND(team_usage, 2) AS team_usage,
    ROUND(
        team_usage / NULLIF(daily_service_usage, 0) * 100,
        2
    ) AS allocation_percentage,
    daily_service_cost * team_usage /
    NULLIF(daily_service_usage, 0) AS allocated_cost
FROM daily_allocation
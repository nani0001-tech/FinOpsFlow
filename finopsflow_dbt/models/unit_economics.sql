WITH non_shared_daily_cost AS (
    SELECT
        CAST(date AS DATE) AS usage_date,
        team,
        SUM(cost) AS daily_cloud_cost
    FROM {{ source('finopsflow', 'cloud_costs') }}
    WHERE service NOT IN (
        'EBS', 'EC2', 'S3', 'CloudFront', 'Lambda'
    )
    GROUP BY CAST(date AS DATE), team
),

shared_daily_cost AS (
    SELECT
        usage_date,
        team,
        SUM(allocated_cost) AS daily_cloud_cost
    FROM {{ ref('daily_shared_cost_allocation') }}
    GROUP BY usage_date, team
),

combined_daily_cost AS (
    SELECT * FROM non_shared_daily_cost
    UNION ALL
    SELECT * FROM shared_daily_cost
),

daily_team_cost AS (
    SELECT
        usage_date,
        team,
        SUM(daily_cloud_cost) AS daily_cloud_cost
    FROM combined_daily_cost
    GROUP BY usage_date, team
),

daily_team_usage AS (
    SELECT
        CAST(date AS DATE) AS usage_date,
        team,
        SUM(dau) AS dau,
        SUM(api_calls) AS api_calls
    FROM {{ source('finopsflow', 'daily_usage') }}
    GROUP BY CAST(date AS DATE), team
),

team_totals AS (
    SELECT
        c.team,
        SUM(c.daily_cloud_cost) AS total_cloud_cost,
        SUM(u.dau) AS total_dau,
        SUM(u.api_calls) AS total_api_calls
    FROM daily_team_cost c
    INNER JOIN daily_team_usage u
        ON c.usage_date = u.usage_date
        AND c.team = u.team
    GROUP BY c.team
)

SELECT
    team,
    ROUND(total_cloud_cost, 2) AS total_cloud_cost,
    total_dau,
    total_api_calls,
    ROUND(total_cloud_cost / NULLIF(total_dau, 0), 6)
        AS cost_per_active_user_day,
    ROUND(total_cloud_cost / NULLIF(total_api_calls, 0), 8)
        AS cost_per_api_call
FROM team_totals
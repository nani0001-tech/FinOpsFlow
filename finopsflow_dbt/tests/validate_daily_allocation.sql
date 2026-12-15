WITH original_cost AS (
    SELECT
        CAST(date AS DATE) AS usage_date,
        service,
        SUM(cost) AS original_cost
    FROM {{ source('finopsflow', 'cloud_costs') }}
    WHERE service IN ('EBS', 'EC2', 'S3', 'CloudFront', 'Lambda')
    GROUP BY 1, 2
),

allocated_cost AS (
    SELECT
        usage_date,
        service,
        SUM(allocated_cost) AS allocated_cost
    FROM {{ ref('daily_shared_cost_allocation') }}
    GROUP BY 1, 2
)

SELECT
    o.usage_date,
    o.service,
    o.original_cost,
    a.allocated_cost
FROM original_cost o
JOIN allocated_cost a
    ON o.usage_date = a.usage_date
    AND o.service = a.service
WHERE ABS(o.original_cost - a.allocated_cost) > 0.02
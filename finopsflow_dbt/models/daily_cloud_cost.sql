
SELECT
    CAST(date AS DATE) AS usage_date,
    team,
    service,
    region,
    SUM(cost) AS total_cost,
    COUNT(*) AS resource_records
FROM read_parquet('D:/project/FinOpsFlow/data/processed/cloud_cost.parquet')
GROUP BY
    CAST(date AS DATE),
    team,
    service,
    region


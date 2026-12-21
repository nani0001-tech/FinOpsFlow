-- Day 9: FOCUS candidate staging model

SELECT
    ChargePeriodStart,
    ServiceName,
    RegionId,
    ResourceId,
    ConsumedQuantity,
    SourceCost,
    SourceUnitCost,
    SourceTeam,
    SourceEnvironment,
    SourceInstanceType
FROM read_parquet('D:/project/FinOpsFlow/data/processed/focus_candidate.parquet')

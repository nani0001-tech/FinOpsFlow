
# FinOpsFlow - Day 2 Work

## Objective
Build the initial data ingestion pipeline and configure DuckDB
for cloud cost analytics.

## Tasks Completed

1. Converted the raw cloud cost CSV dataset into Parquet format.
2. Verified the Parquet dataset contains 66,427 records and 11 columns.
3. Tested direct Parquet querying using DuckDB.
4. Created a persistent DuckDB database: finopsflow.duckdb.
5. Created a reusable DuckDB view: cloud_costs.
6. Verified database persistence across separate Python executions.
7. Calculated total cloud cost by service.
8. Analyzed monthly cloud spending.
9. Analyzed cloud spending by team.
10. Analyzed cloud spending by region.

## Files Created

- src/convert_to_parquet.py
- src/test_duckdb.py
- src/verify_database.py
- src/cloud_cost_analysis.py
- data/processed/cloud_cost.parquet
- data/processed/finopsflow.duckdb

## Dataset Summary

- Total records: 66,427
- Total columns: 11
- Unique services: 8
- Total cloud cost: 926,159.01

## Technology Used

- Python
- Pandas
- PyArrow
- DuckDB
- SQL
- Parquet

## Important Note

The current dataset is synthetic cloud-cost data used for
initial pipeline development. Actual AWS CUR and Azure billing
data integration is still pending.

## Day 2 Outcome

Successfully developed and tested the initial CSV-to-Parquet
ingestion workflow and persistent DuckDB analytics database.

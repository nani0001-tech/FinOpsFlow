# Day 3 – DAU Integration and Unit Economics using dbt

## 1. Objective

The objective of Day 3 was to integrate Daily Active Users (DAU) and API usage data with cloud billing data, build Unit Economics models using dbt, and implement data-quality tests.

## 2. Work Completed

### Task 1: Generate DAU Dataset

Created a synthetic Daily Active Users dataset using Python and Pandas.

**File:** `src/generate_dau_data.py`

Dataset details:
- Total records: 2,735
- Columns: 4
- Teams: 5
- Date range: 2023-01-01 to 2024-06-30

Columns:
- `date`
- `team`
- `dau`
- `api_calls`

Output file: `data/raw/daily_active_users.csv`

### Task 2: Load DAU Data into DuckDB

Created a Python script to load the DAU dataset into the existing DuckDB database.

**File:** `src/load_dau_data.py`

Created database table:

`daily_usage`

Verified that all 2,735 records were loaded successfully.

### Task 3: Integrate Cloud Cost and Usage Data

Created a SQL-based join between cloud billing records and daily usage records using:

- Date
- Team

**File:** `src/test_usage_join.py`

This integration connects infrastructure spending with application usage.

### Task 4: Build Unit Economics Model

Created a dbt SQL model to calculate team-level cloud cost and usage metrics.

**File:** `finopsflow_dbt/models/unit_economics.sql`

Metrics calculated:

1. Total Cloud Cost
2. Total DAU (active-user-days)
3. Total API Calls
4. Cost per Active User-Day
5. Cost per API Call

The model aggregates cloud costs and usage separately before joining them to prevent duplicate usage counting.

### Task 5: Configure dbt with DuckDB

Installed and configured the dbt DuckDB adapter.

Tools and versions:
- dbt Core: 1.12.8
- DuckDB Adapter: 1.11.1

Configured the dbt project and database connection.

**Configuration files:**
- `finopsflow_dbt/dbt_project.yml`
- `finopsflow_dbt/models/sources.yml`

### Task 6: Create Daily Cloud Cost Model

Created a dbt model to aggregate cloud costs by:

- Date
- Team
- Service
- Region

**File:** `finopsflow_dbt/models/daily_cloud_cost.sql`

### Task 7: Implement Data Quality Tests

Created dbt schema tests.

**File:** `finopsflow_dbt/models/schema.yml`

Implemented:
- Not-null tests for important columns.
- Unique test for team names in the Unit Economics model.

**Test execution:**

```bash
dbt test
```

Result:
- Total tests: 8
- Passed: 8
- Failed: 0
- Warnings: 0

## 3. Unit Economics Results

| Team | Total Cloud Cost |
|---|---:|
| Data-Analytics | 95,324.01 |
| Marketing-Web | 54,341.21 |
| Engineering | 257,654.41 |
| ML-Research | 201,001.02 |
| Platform-DevOps | 317,838.36 |

Additional metrics include total active-user-days, API calls, cost per active-user-day, and cost per API call.

## 4. Project Structure – New Day 3 Files

```text
FinOpsFlow/
│
├── data/
│   └── raw/
│       └── daily_active_users.csv
│
├── src/
│   ├── generate_dau_data.py
│   ├── load_dau_data.py
│   ├── test_usage_join.py
│   └── unit_economics.py
│
└── finopsflow_dbt/
    ├── dbt_project.yml
    ├── models/
    │   ├── daily_cloud_cost.sql
    │   ├── unit_economics.sql
    │   ├── sources.yml
    │   └── schema.yml
    └── README.md
```

## 5. Commands Executed

```bash
python src/generate_dau_data.py

python src/load_dau_data.py

dbt debug

dbt run --select daily_cloud_cost unit_economics

dbt run --select unit_economics

dbt show --select unit_economics --limit 10

dbt test
```

## 6. GitHub Progress

**Repository:** https://github.com/nani0001-tech/FinOpsFlow

**Branch:** main

**Commit ID:** df465ea

**Commit Message:**

```text
Day 3: Integrate DAU data and build dbt unit economics models with data quality tests
```

Successfully committed and pushed Day 3 work to GitHub.

## 7. Current Limitations and Future Improvements

- The DAU dataset is synthetic and used for prototype development.
- Actual AWS CUR and Azure billing integrations are still pending.
- Mathematical allocation of shared infrastructure costs across teams and users is not yet implemented.
- Unit Economics metrics should be validated against real application usage data.

## 8. Day 3 Outcome

Successfully integrated cloud cost and application usage data, configured dbt with DuckDB, developed daily cloud cost and Unit Economics models, and passed all eight configured data-quality tests.

**Day 3 development and GitHub submission completed successfully.**
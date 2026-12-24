# Day 10 - Streamlit Financial Dashboard

## Objective
Build a web-based financial dashboard using Streamlit and the existing DuckDB database.

## Tasks Completed

1. Installed Streamlit 1.69.0.
2. Added Streamlit to requirements.txt.
3. Connected the dashboard to data/processed/finopsflow.duckdb.
4. Displayed total cloud cost, number of teams, and number of cloud services.
5. Created a daily cloud spending trend chart.
6. Created a cloud cost by service chart and table.
7. Displayed team cost and unit economics.
8. Created a cloud cost allocation Sankey diagram.
9. Created a cloud cost breakdown waterfall chart.
10. Updated table formatting and replaced deprecated chart-width settings.

## Database Tables and Views Used
- cloud_costs
- daily_cloud_cost
- unit_economics
- sankey_cost_flow

## Dashboard Verification

- Total Cloud Cost: 926159.01
- Teams: 5
- Cloud Services: 8
- Service cost chart: Verified
- Daily spending chart: Verified
- Team economics table: Verified
- Team cost chart: Verified
- Sankey diagram: Verified
- Waterfall chart: Verified

## Files Created or Updated
- app.py
- requirements.txt
- DAY10_WORK.md

## Technology
- Python
- Streamlit
- DuckDB
- Pandas
- Plotly

## Result
Successfully implemented and tested the FinOpsFlow financial dashboard locally at http://localhost:8501.

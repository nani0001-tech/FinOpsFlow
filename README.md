# FinOpsFlow
## Cloud Cost Intelligence & Unit Economics Engine

FinOpsFlow is a cloud cost analytics project developed during the Data Analytics internship at Infotact Solutions.

The project processes cloud billing and operational usage data to analyze cloud spending, allocate shared costs, calculate team-level unit economics, detect unusual spending patterns, and visualize financial information through an interactive dashboard.

## Project Objectives

- Collect, clean, and validate cloud billing data.
- Store and analyze data using Parquet and DuckDB.
- Standardize billing data into a FOCUS candidate structure.
- Calculate shared cost allocation and unit economics.
- Detect unusual cloud spending patterns.
- Visualize cloud costs using Sankey and Waterfall charts.
- Present analytical results through a Streamlit dashboard.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Storage | Parquet, DuckDB |
| Data Transformation | dbt Core, dbt-duckdb |
| Visualization | Plotly |
| Dashboard | Streamlit |
| Machine Learning | Scikit-learn, Isolation Forest |
| Notifications | Requests, Webhooks |

## Project Structure

```text
FinOpsFlow/
|
|-- app.py
|-- requirements.txt
|-- README.md
|-- FOCUS_MAPPING.md
|
|-- data/
|   |-- raw/
|   |-- processed/
|
|-- src/
|   |-- data_quality.py
|   |-- inspect_data.py
|   |-- convert_to_parquet.py
|   |-- cloud_cost_analysis.py
|   |-- unit_economics.py
|   |-- allocate_shared_costs.py
|   |-- standardize_focus.py
|   |-- detect_cost_anomalies.py
|   |-- send_webhook_alerts.py
|   |-- visualize_sankey.py
|   |-- visualize_waterfall.py
|
|-- finopsflow_dbt/
|   |-- models/
|   |-- tests/
|
|-- DAY*_WORK.md

### 2. Create a virtual environment

python -m venv .venv

### 3. Activate the environment (Windows PowerShell)

.venv\Scripts\Activate.ps1

### 4. Install Python dependencies

pip install -r requirements.txt

### 5. Install dbt dependencies

pip install dbt-core==1.12.8 dbt-duckdb==1.11.1

### 6. Run the dashboard

streamlit run app.py

Open http://localhost:8501 in your browser.

Note: The dashboard requires data/processed/finopsflow.duckdb.
Webhook alerts require the appropriate environment configuration.

## Project Verification

- Data quality reports.
- dbt transformation models and tests.
- Anomaly detection outputs.
- Analytical visualizations.
- Streamlit dashboard.

## Project Information

- Organization: Infotact Solutions
- Internship Role: Data Associate L1 Intern
- Domain: Data Analytics
- Project: FinOpsFlow - Cloud Cost Intelligence & Unit Economics Engine

## Repository

GitHub: https://github.com/nani0001-tech/FinOpsFlow


## Main Features

### 1. Data Processing
- Dataset inspection and validation.
- Missing-value handling.
- CSV-to-Parquet conversion.
- DuckDB database preparation.

### 2. Cost Analysis
- Cloud service cost analysis.
- Daily cloud spending analysis.
- Shared cost allocation.
- Team-level unit economics.

### 3. FOCUS Standardization
- Initial mapping of cloud billing fields to a FOCUS candidate structure.
- dbt staging transformation.
- This candidate mapping does not establish complete FOCUS 1.0 compliance.

### 4. Anomaly Detection
- Isolation Forest-based spending anomaly detection.
- Anomaly analysis and reporting.
- Webhook-based alert delivery.

### 5. Financial Visualizations
- Sankey cost allocation visualization.
- Waterfall cost analysis.
- Interactive Streamlit dashboard.

## Dashboard

The dashboard presents:
- Total cloud spending.
- Number of teams and services.
- Daily spending trends.
- Service-wise cost analysis.
- Team-wise cost and unit economics.
- Sankey cost allocation.
- Waterfall cost breakdown.

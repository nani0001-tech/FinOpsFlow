# FinOpsFlow
## Cloud Cost Intelligence & Unit Economics Engine

### 1. Abstract

FinOpsFlow is a cloud cost intelligence and unit economics analytics project developed to analyze cloud billing data and provide meaningful insights into cloud expenditure.

The project uses Python, Pandas, DuckDB, dbt and Streamlit to process, transform, analyze and visualize cloud cost information.

The system processes a cloud billing dataset containing 66,427 records across eight cloud services. It performs data cleaning, data quality validation, analytical transformations, shared cost allocation and unit economics calculations.

An Isolation Forest model is used to identify unusual cloud spending patterns. Interactive visualizations, including Sankey and Waterfall charts, help explain cost distribution and allocation. A Streamlit dashboard presents the results in an accessible format.

The main objective is to support better understanding of cloud expenditure and help identify areas that require further cost investigation.

### 2. Introduction

Cloud services are widely used by organizations to support applications, data processing, storage and business operations. As cloud usage grows, monitoring and understanding cloud expenditure becomes increasingly important.

FinOpsFlow addresses this need by organizing cloud billing information into a structured analytical workflow.

The project combines data engineering, analytical processing, anomaly detection and interactive visualization to provide a consolidated view of cloud spending.

The system analyzes expenditure across teams, regions, services and time periods. It also calculates unit economics using operational usage metrics such as Daily Active Users (DAU) and API calls.

The project was developed as part of the Data Associate L1 Internship at Infotact Solutions.

### 3. Problem Statement

Organizations may find it difficult to understand cloud expenditure when billing information is distributed across multiple services, teams and regions.

Raw billing data may contain missing values and require preprocessing before meaningful analysis.

Without a structured analytical system, identifying spending trends, understanding cost allocation and detecting unusual spending patterns can be challenging.

FinOpsFlow aims to address these challenges through data processing, analytical transformations, anomaly detection and dashboard-based reporting.

### 4. Project Objectives

1. Collect and inspect cloud billing data.
2. Clean and validate billing records.
3. Convert processed data into efficient analytical formats.
4. Configure DuckDB for analytical queries.
5. Perform cloud cost analysis across services, teams and regions.
6. Implement initial FOCUS candidate standardization.
7. Calculate unit economics using operational usage data.
8. Identify unusual spending patterns using anomaly detection.
9. Visualize cloud expenditure using Sankey and Waterfall charts.
10. Develop an interactive financial dashboard.
11. Generate actionable business insights.

### 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Main programming language |
| Pandas | Data cleaning and analysis |
| PyArrow | Parquet data processing |
| DuckDB | Analytical database |
| dbt Core | Data transformations and testing |
| dbt-duckdb | DuckDB integration with dbt |
| Scikit-learn | Anomaly detection |
| Requests | Webhook notifications |
| Plotly | Interactive visualizations |
| Streamlit | Financial dashboard |
| Git and GitHub | Version control and collaboration |

### 6. System Architecture

FinOpsFlow follows a data processing and analytics workflow.

#### 6.1 Data Ingestion
Cloud billing data is collected in CSV format and inspected using Python.

#### 6.2 Data Cleaning
Missing values and data quality issues are examined. The cleaned dataset is prepared for further processing.

#### 6.3 Data Storage
The cleaned billing dataset is converted into Parquet format and stored in DuckDB for analytical queries.

#### 6.4 Data Transformation
dbt models transform the billing information into daily cloud cost, shared cost allocation, unit economics and FOCUS candidate datasets.

#### 6.5 Analytics
Python and SQL are used to analyze cloud spending, identify cost patterns and calculate operational unit economics.

#### 6.6 Anomaly Detection
An Isolation Forest model identifies unusual daily cloud spending observations.

#### 6.7 Visualization
Plotly generates Sankey and Waterfall visualizations. Streamlit presents the analytical results through an interactive dashboard.

#### 6.8 Notification
Webhook integration sends notifications for detected spending anomalies.

### 7. Dataset and Data Preprocessing

#### 7.1 Dataset Description

The project uses a cloud billing dataset containing 66,427 records and 11 columns.

The dataset includes the following fields:

- date
- team
- service
- region
- resource_id
- environment
- instance_type
- usage_amount
- unit_cost
- cost
- month

The dataset covers cloud expenditure across eight services and five teams.

#### 7.2 Data Quality Inspection

The initial dataset was inspected for missing values, duplicate records and billing calculation consistency.

Missing instance_type values were identified for services such as EBS, S3, Lambda and CloudFront.

#### 7.3 Data Cleaning

Missing instance_type values were replaced with "Not Applicable" where the field was not available.

The cleaned dataset was saved as:

data/processed/cloud_cost_cleaned.csv

#### 7.4 Data Format Conversion

The cleaned cloud billing data was converted from CSV to Parquet format to support efficient analytical processing.

Output file:

data/processed/cloud_cost.parquet

#### 7.5 Database Preparation

DuckDB was configured as the analytical database.

The processed cloud billing records were loaded into DuckDB and made available through the cloud_costs view.

The database contains 66,427 records for analytical operations.

### 8. Cloud Cost Analysis

Cloud expenditure was analyzed across different dimensions, including services, teams, regions and months.

#### 8.1 Overall Spending

Total cloud expenditure analyzed:

926,159.01

Number of cloud services: 8

Number of teams: 5

#### 8.2 Service-wise Analysis

EBS was the highest-spending service, followed by EC2 and SageMaker.

The analysis helps identify which cloud services contribute most to overall expenditure.

#### 8.3 Team-wise Analysis

Platform-DevOps was the highest-spending team in the raw billing analysis.

Team-wise analysis helps understand how cloud expenditure is distributed across organizational teams.

#### 8.4 Region-wise Analysis

The us-east-1 region contributed the largest share of cloud expenditure, followed by us-west-2.

Regional analysis helps identify geographical spending concentration.

#### 8.5 Monthly Analysis

Monthly cloud spending was analyzed from January 2023 to June 2024.

The results showed a generally increasing spending trend with some monthly fluctuations.

### 9. FOCUS Standardization

FOCUS stands for FinOps Open Cost and Usage Specification.

The project implements an initial candidate mapping to organize cloud billing fields into a standardized structure.

The implementation includes:

- Mapping source billing columns to candidate FOCUS fields.
- Preparing standardized candidate billing records.
- Saving the transformed dataset in Parquet format.
- Integrating the candidate dataset into dbt staging models.

Output file:

data/processed/focus_candidate.parquet

The mapping is an initial candidate implementation and has not been verified for complete FOCUS 1.0 compliance.

### 10. Unit Economics Pipeline

Unit economics analysis connects cloud expenditure with operational usage information.

#### 10.1 Operational Usage Data

Daily Active Users (DAU) and API call information were prepared and loaded for analytical processing.

#### 10.2 Shared Cost Allocation

Shared cloud service costs were allocated across teams using usage information.

The allocation process covers services such as EBS, EC2, S3, CloudFront and Lambda.

#### 10.3 dbt Transformations

dbt models were developed for:

- Daily cloud cost.
- Daily shared cost allocation.
- Unit economics.
- Sankey cost flow.
- FOCUS candidate staging.

#### 10.4 Unit Economics Results

The unit economics pipeline combines cloud expenditure and operational usage metrics to support team-level cost analysis.

The resulting data is made available to the financial dashboard.

### 11. Data Validation and Testing

dbt data tests were executed to validate the analytical models.

The test results were:

| Test Result | Count |
|---|---:|
| PASS | 9 |
| FAIL | 0 |
| WARN | 0 |
| ERROR | 0 |

All nine configured data tests passed successfully.

The tests included null checks, uniqueness validation and daily cost allocation validation.

### 12. Anomaly Detection

FinOpsFlow uses the Isolation Forest algorithm from Scikit-learn to identify unusual cloud spending patterns.

#### 12.1 Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | Isolation Forest |
| n_estimators | 100 |
| contamination | 0.03 |
| random_state | 42 |

#### 12.2 Detection Results

- Daily observations analyzed: 547
- High-cost anomalies detected: 7

The results are stored in:

data/processed/cost_anomalies.csv

The output contains:

- Usage date
- Daily total cost
- Anomaly label
- Anomaly score
- Status

#### 12.3 Service-level Anomaly Analysis

A service-level report was prepared to compare normal average spending with anomaly-period average spending.

Redshift showed the highest percentage increase at 165.41%, followed by CloudFront at 88.12%.

These observations identify unusual spending patterns and do not independently establish billing errors.

### 13. Webhook Notifications

A webhook-based notification mechanism was implemented to send alerts for detected unusual cloud spending.

The Requests library was used to send HTTP POST notifications to a webhook testing receiver.

#### Testing Results

- Total anomaly alerts: 7
- Successful deliveries: 7
- Failed deliveries: 0
- HTTP response status: 200

The webhook integration was successfully tested using Webhook.site.

### 14. Financial Dashboard and Visualizations

An interactive financial dashboard was developed using Streamlit.

The dashboard connects to the DuckDB database and presents cloud expenditure information through charts, tables and summary metrics.

#### 14.1 Dashboard Features

1. Total cloud spending overview.
2. Number of teams and cloud services.
3. Daily cloud spending trend.
4. Service-wise cost analysis.
5. Team-wise cost analysis.
6. Unit economics information.
7. Sankey cost allocation visualization.
8. Waterfall cost breakdown visualization.

#### 14.2 Sankey Visualization

The Sankey diagram illustrates the flow of cloud expenditure across teams and cloud services.

It helps users understand how cloud costs are distributed between different teams and services.

Output file:

data/processed/sankey_cost_flow.html

#### 14.3 Waterfall Visualization

The Waterfall chart presents the contribution of individual cloud services to overall expenditure.

It helps identify the services contributing most to total cloud spending.

Output file:

data/processed/waterfall_cost_analysis.html

#### 14.4 Dashboard Verification

The Streamlit application was launched and inspected successfully.

The main dashboard metrics, charts, tables, Sankey visualization and Waterfall visualization were visible without reported errors.

Main application file:

app.py

### 15. Business Insights and Recommendations

The analysis generated the following business observations:

1. Total cloud expenditure was 926,159.01.
2. Platform-DevOps was the highest-spending team in the raw billing analysis.
3. us-east-1 was the highest-spending region.
4. EBS was the largest cloud service cost contributor.
5. EBS and EC2 together contributed approximately 62.45% of total cloud expenditure.
6. Redshift had the highest percentage increase during anomaly periods at 165.41%.
7. CloudFront had the second-highest anomaly-period increase at 88.12%.

#### Recommendations

- Review EBS storage allocation.
- Investigate EC2 resource utilization.
- Examine unusual Redshift spending.
- Review CloudFront traffic and data transfer.
- Monitor high-spending teams and regions.

These recommendations identify areas for further investigation. Actual cost savings must be validated against resource usage and business requirements.

### 16. Challenges and Learning Outcomes

During the development of FinOpsFlow, several technical areas were explored and implemented.

#### Challenges
- Handling missing values in cloud billing data.
- Preparing billing records for analytical processing.
- Integrating DuckDB with dbt.
- Connecting operational usage data with cloud expenditure.
- Implementing shared cost allocation.
- Developing anomaly detection and webhook notifications.
- Building interactive financial visualizations.

#### Learning Outcomes
- Practical Python data analysis.
- Data cleaning and validation.
- Parquet-based data processing.
- DuckDB analytical queries.
- dbt transformations and testing.
- Unit economics analysis.
- Isolation Forest anomaly detection.
- Plotly visualizations and Streamlit dashboard development.
- Git and GitHub version control.

### 17. Conclusion

FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine was developed to provide a structured approach to cloud cost analysis.

The project combines data preprocessing, DuckDB analytical storage, dbt transformations, unit economics, anomaly detection, webhook notifications and interactive visualizations.

The completed dashboard provides an overview of cloud expenditure across teams, services, regions and time periods.

The project also demonstrates how unusual spending observations and business insights can support further cloud cost investigation.

### 18. Future Scope

Possible future improvements include:

1. Integration with live cloud billing APIs.
2. Validation against the complete FOCUS specification.
3. Integration with production notification services.
4. More advanced cost forecasting.
5. Additional operational usage metrics.
6. Deployment of the dashboard to a production environment.

### 19. Project Deliverables

| Deliverable | File or Component |
|---|---|
| Source code | src/ and app.py |
| Project documentation | README.md |
| Business insights | BUSINESS_INSIGHTS.md |
| FOCUS mapping documentation | FOCUS_MAPPING.md |
| Analytical database | finopsflow.duckdb |
| Interactive dashboard | app.py |
| Anomaly results | cost_anomalies.csv |
| Sankey visualization | sankey_cost_flow.html |
| Waterfall visualization | waterfall_cost_analysis.html |
| Final project report | FINAL_PROJECT_REPORT.md |

### 20. Project Repository

GitHub Repository:

https://github.com/nani0001-tech/FinOpsFlow

Branch: main

Project: FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

Organization: Infotact Solutions

Internship Role: Data Associate L1 Intern

Domain: Data Analytics

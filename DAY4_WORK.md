# FinOpsFlow – Day 4 Work Documentation

## 1. Day 4 Overview

**Project:** FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine  
**Day:** 4  
**Focus Areas:**
- Shared infrastructure cost allocation
- Improved unit economics
- Cloud cost anomaly detection
- Service-level anomaly investigation
- Sankey cost-flow data preparation

## 2. Shared Infrastructure Cost Allocation

### Objective
Distribute shared cloud service costs among teams based on their usage.

### Services considered
- EBS
- EC2
- S3
- CloudFront
- Lambda

### Implementation
Created:

`src/allocate_shared_costs.py`

The script calculates each team's usage percentage within a service and distributes the service cost proportionally.

Also created the dbt model:

`finopsflow_dbt/models/daily_shared_cost_allocation.sql`

This model performs daily usage-based cost allocation.

### Validation
Created the dbt test:

`finopsflow_dbt/tests/validate_daily_allocation.sql`

The test checks whether allocated daily costs reconcile with original service costs.

**Result:** Allocation reconciliation test passed.

## 3. Improved Unit Economics

Updated:

`finopsflow_dbt/models/unit_economics.sql`

The model combines:
- Non-shared infrastructure costs
- Allocated shared infrastructure costs
- Daily Active Users (DAU)
- API calls

### Metrics calculated
1. Total Cloud Cost
2. Total DAU
3. Total API Calls
4. Cost per Active User Day
5. Cost per API Call

### Team-level results

| Team | Total Cloud Cost |
|---|---:|
| Platform-DevOps | 306,203.31 |
| Engineering | 254,947.40 |
| ML-Research | 204,827.11 |
| Data-Analytics | 98,870.32 |
| Marketing-Web | 61,310.87 |
| **Total** | **926,159.01** |

The updated team-level costs reconcile with the original cloud spending total.

## 4. Cloud Cost Anomaly Detection

### Objective
Identify unusual increases in daily cloud spending.

### Technology
- Python
- Pandas
- Scikit-learn
- Isolation Forest

Installed and verified Scikit-learn in the Python virtual environment.

### Files created

- `src/prepare_anomaly_data.py`
- `src/detect_cost_anomalies.py`
- `src/analyze_anomaly_details.py`

### Implementation
1. Aggregated cloud spending by date.
2. Prepared daily spending data.
3. Applied the Isolation Forest algorithm.
4. Used 100 estimators.
5. Set contamination to 3%.
6. Identified unusually high-cost days.
7. Calculated deviations from average spending.

### Results

| Metric | Result |
|---|---:|
| Days analyzed | 547 |
| High-cost anomalies detected | 7 |
| Average daily cost | 1,693.16 |
| Median daily cost | 1,730.45 |
| Maximum deviation from average | 37.19% |

### Detected anomaly dates

- 2023-11-28
- 2023-11-29
- 2023-11-30
- 2024-05-29
- 2024-05-30
- 2024-06-25
- 2024-06-28

Output:

`data/processed/cost_anomalies.csv`

## 5. Service-Level Anomaly Investigation

### Objective
Identify which cloud services contributed to unusual spending.

### Files created

- `src/investigate_anomaly_services.py`
- `src/compare_service_baseline.py`
- `src/create_service_comparison.py`

### Service comparison results

| Service | Normal Average | Anomaly Average | Increase |
|---|---:|---:|---:|
| Redshift | 73.17 | 194.20 | 165.41% |
| CloudFront | 110.48 | 207.83 | 88.12% |
| EBS | 719.95 | 963.98 | 33.90% |
| SageMaker | 202.03 | 266.36 | 31.84% |
| EC2 | 337.41 | 391.89 | 16.15% |
| Lambda | 4.94 | 5.50 | 11.18% |
| RDS | 83.25 | 90.53 | 8.74% |
| S3 | 161.92 | 172.10 | 6.28% |

### Observation
Redshift and CloudFront showed the largest percentage increases on detected anomaly dates. EBS had the highest absolute average spending among these services.

Output:

`data/processed/service_anomaly_report.csv`

## 6. Sankey Cost-Flow Model

### Objective
Prepare data to visualize how total cloud spending flows through business teams into cloud services.

### Model created

`finopsflow_dbt/models/sankey_cost_flow.sql`

### Flow structure

Total Cloud Spend → Business Teams → Cloud Services

The model combines:
- Non-shared service costs
- Usage-based allocated shared service costs
- Team-level service spending

### Python export script

Created:

`src/export_sankey_data.py`

Exported the model output to:

`data/processed/sankey_cost_flow.csv`

### Export results

| Metric | Result |
|---|---:|
| Flow records | 25 |
| Total cloud spend | 926,159.01 |
| Business teams | 5 |
| Team-to-service flows | 20 |

### Team flow reconciliation

| Team | Difference |
|---|---:|
| Data-Analytics | 0.00 |
| Engineering | 0.01 |
| ML-Research | -0.01 |
| Marketing-Web | 0.00 |
| Platform-DevOps | 0.00 |

All five team flows matched within 0.01 rounding tolerance.

## 7. dbt Data Quality Testing

Executed:

`dbt test`

Results:

- Total tests: 9
- Passed: 9
- Failed: 0
- Warnings: 0

All existing data-quality tests and the daily allocation reconciliation test passed.

## 8. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and anomaly detection |
| Pandas | Data manipulation |
| DuckDB | Analytical database |
| dbt Core | SQL transformations and testing |
| Scikit-learn | Isolation Forest algorithm |
| SQL | Cost allocation and analytical models |
| Parquet | Efficient data storage |
| CSV | Data exchange and visualization input |

## 9. Day 4 Files Created

### Python scripts
- `src/allocate_shared_costs.py`
- `src/inspect_shared_costs.py`
- `src/prepare_anomaly_data.py`
- `src/detect_cost_anomalies.py`
- `src/analyze_anomaly_details.py`
- `src/investigate_anomaly_services.py`
- `src/compare_service_baseline.py`
- `src/create_service_comparison.py`
- `src/export_sankey_data.py`

### dbt files
- `finopsflow_dbt/models/daily_shared_cost_allocation.sql`
- `finopsflow_dbt/models/unit_economics.sql`
- `finopsflow_dbt/models/sankey_cost_flow.sql`
- `finopsflow_dbt/tests/validate_daily_allocation.sql`

### Generated outputs
- `data/processed/daily_cloud_spend.csv`
- `data/processed/cost_anomalies.csv`
- `data/processed/service_anomaly_report.csv`
- `data/processed/sankey_cost_flow.csv`

## 10. Limitations and Future Improvements

1. The current billing dataset is a sample dataset, not a direct AWS CUR or Azure billing export.
2. Shared infrastructure allocation is a usage-based prototype. The dataset does not identify shared versus dedicated resources.
3. DAU and API call data are synthetic.
4. Isolation Forest identifies statistical anomalies, not confirmed billing incidents.
5. Anomaly detection currently uses daily total spending as its input feature.
6. Webhook notifications have not yet been implemented.
7. Sankey data is prepared and validated, but dashboard visualization is still pending.

## 11. Day 4 Final Outcome

Successfully implemented usage-based shared service cost allocation, improved unit economics, developed an Isolation Forest anomaly detection prototype, investigated service-level spending increases, and prepared validated Sankey cost-flow data.

**Final cloud spending reconciled: 926,159.01**

**dbt tests passed: 9/9**

**Day 4 core data engineering tasks completed.**
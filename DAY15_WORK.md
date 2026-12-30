# Day 2 - Unit Economics Join Verification

## Objective
Verify the Unit Economics pipeline joins cloud billing costs with daily active users (DAU) and API calls correctly.

## Work Completed
1. Reviewed the existing dbt unit_economics.sql model.
2. Rebuilt the Unit Economics model successfully using dbt.
3. Retrieved and verified results for all five teams.
4. Validated daily cloud cost and usage join coverage.
5. Checked total cloud cost reconciliation.
6. Inspected the standalone Python unit_economics.py script.
7. Checked project files for references to the standalone script.

## Validation Results

### Model Execution
- Command: dbt run --select unit_economics
- Result: PASS
- Models executed: 1
- Errors: 0

### Daily Join Coverage
| Metric | Result |
|---|---:|
| Cloud cost date/team records | 2,735 |
| DAU date/team records | 2,735 |
| Matched records | 2,735 |
| Cost records without usage | 0 |
| Usage records without cost | 0 |
| Join coverage | 100% |

### Cost Reconciliation
| Metric | Amount |
|---|---:|
| Original cloud cost | 926,159.01 |
| Unit Economics cost | 926,159.01 |
| Difference | 0.00 |

### Unit Economics Results
| Team | Cloud Cost | Cost per Active User Day | Cost per API Call |
|---|---:|---:|---:|
| Platform-DevOps | 306203.31 | 0.483802 | 0.024190 |
| Engineering | 254947.40 | 0.281272 | 0.011251 |
| ML-Research | 204827.11 | 0.173596 | 0.005787 |
| Data-Analytics | 98870.32 | 0.068026 | 0.001944 |
| Marketing-Web | 61310.87 | 0.035503 | 0.000888 |

## Finding
The dbt model aggregates cloud costs and usage separately by date and team before joining them. This avoids multiplying DAU and API-call values across individual cloud resource records.

The standalone src/unit_economics.py script joins raw billing records directly with daily usage records and may therefore duplicate usage values. No other project references to this script were found. It was left unchanged.

## Outcome
The dbt Unit Economics model passed the inspected join and cost reconciliation checks. All 2,735 daily date/team combinations matched, and total cloud cost reconciled with zero difference.

## Status
Day 2 completed.

# Day 4 - Unit Economics Calculation Verification

## Objective
Verify the accuracy of cost per active-user-day and cost per API call calculations.

## Work Completed
1. Reviewed the dbt unit_economics.sql model.
2. Independently recalculated both metrics for all five teams.
3. Compared independent calculations with dbt model results.
4. Checked DAU and API-call denominators.
5. Verified missing and invalid unit economics values.
6. Calculated overall unit economics across all teams.

## Team-Level Results

| Team | Cost per Active User Day | Cost per API Call |
|---|---:|---:|
| Data-Analytics | 0.068026 | 0.001944 |
| Engineering | 0.281272 | 0.011251 |
| ML-Research | 0.173596 | 0.005787 |
| Marketing-Web | 0.035503 | 0.000888 |
| Platform-DevOps | 0.483802 | 0.024190 |

Independent calculations matched the dbt model results for all five teams.

## Denominator Quality

| Validation | Result |
|---|---:|
| Teams | 5 |
| Invalid DAU | 0 |
| Invalid API calls | 0 |
| Missing user cost | 0 |
| Missing API cost | 0 |

## Overall Unit Economics

| Metric | Result |
|---|---:|
| Total cloud cost | 926159.01 |
| Total DAU across daily records | 5899550 |
| Total API calls | 190661500 |
| Overall cost per active-user-day | 0.156988 |
| Overall cost per API call | 0.004858 |

## Formula Definitions

Cost per Active User Day = Total Cloud Cost / Total DAU

Cost per API Call = Total Cloud Cost / Total API Calls

Overall metrics use total cost divided by total usage rather than averaging team-level ratios.

The source dataset does not establish a currency, so no currency symbol is assigned.

## Outcome
Both unit economics calculations passed independent verification. All five teams have valid DAU and API-call denominators, with no missing calculated metrics.

## Status
Day 4 completed.

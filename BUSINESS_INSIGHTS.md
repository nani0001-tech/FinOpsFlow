# FinOpsFlow – Business Insights Report

## 1. Project Overview
This report summarizes cloud spending patterns, team-wise costs, regional distribution, service-wise spending, and unusual spending observations.

## 2. Overall Cloud Spending
- Total cloud spending: 926,159.01
- Dataset records: 66,427
- Analysis period: January 2023 to June 2024
- Number of teams: 5
- Number of services: 8

## 3. Team-wise Spending
| Team | Total Cost |
|---|---:|
| Platform-DevOps | 317,838.36 |
| Engineering | 257,654.41 |
| ML-Research | 201,001.02 |
| Data-Analytics | 95,324.01 |
| Marketing-Web | 54,341.21 |

Insight: Platform-DevOps is the highest-spending team. The top three teams account for approximately 83.84% of total spending.

## 4. Region-wise Spending
| Region | Total Cost |
|---|---:|
| us-east-1 | 571,091.82 |
| us-west-2 | 274,257.36 |
| eu-west-1 | 49,828.40 |
| ap-south-1 | 30,981.43 |

Insight: The us-east-1 region contributes approximately 61.66% of total spending. The two US regions together account for approximately 91.27%.

## 5. Service-wise Spending
| Service | Total Cost |
|---|---:|
| EBS | 393,810.13 |
| EC2 | 184,565.00 |
| SageMaker | 110,512.81 |
| S3 | 88,571.64 |
| CloudFront | 60,431.22 |
| RDS | 45,540.02 |
| Redshift | 40,024.03 |
| Lambda | 2,704.18 |

Insight: EBS is the largest cost contributor at approximately 42.52%. EBS and EC2 together contribute approximately 62.45%.

## 6. Monthly Spending Observations
- January 2023: 40,716.52
- December 2023: 55,217.06
- June 2024: 58,964.93

Insight: Monthly spending generally increased over the observed period, with some fluctuations.

## 7. Anomaly Observations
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

Insight:
- Redshift has the highest percentage increase during anomaly periods.
- CloudFront has the second-highest percentage increase.
- EBS has the highest absolute average spending among the listed services.

The anomaly observations indicate unusual spending patterns and do not confirm billing errors.

## 8. Cost Optimization Recommendations
1. Review EBS storage allocation and identify potentially unused resources.
2. Review EC2 resource utilization.
3. Investigate Redshift usage during unusual spending periods.
4. Examine CloudFront traffic and data transfer patterns.
5. Monitor high-spending teams and regions.

These are investigation recommendations. Actual savings must be validated against resource usage and business requirements.

## 9. Conclusion
FinOpsFlow provides cloud spending analysis across teams, regions, services, and time periods. It also identifies unusual spending patterns and presents financial information through interactive visualizations and a dashboard.

The analysis helps prioritize areas for further cost investigation and supports data-driven cloud cost management.

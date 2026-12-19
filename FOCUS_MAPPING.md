# FOCUS 1.0 Mapping – FinOpsFlow

## Source Dataset
File: data/processed/cloud_cost.parquet
Rows: 66,427

## Column Mapping

| Source Column | Target FOCUS Column | Status | Notes |
|---|---|---|---|
| date | ChargePeriodStart | Provisional | Requires confirmation of date meaning |
| team | Tags | Provisional | Could represent an organizational team |
| service | ServiceName | Direct candidate | Represents cloud service names |
| region | RegionId | Direct candidate | Represents cloud regions |
| resource_id | ResourceId | Direct candidate | Represents resource identifiers |
| environment | Tags | Provisional | Could represent an environment tag |
| instance_type | ResourceType | Provisional | Requires confirmation of resource type meaning |
| usage_amount | ConsumedQuantity | Provisional | Requires confirmation of usage measurement |
| cost | EffectiveCost | Unverified | Cannot confirm FOCUS EffectiveCost semantics from source data |
| unit_cost | No direct mapping | Unsupported | Pricing semantics are undocumented |
| month | Derived field | Derived | Can be derived from date |

## Unsupported Information

The source dataset does not currently provide:
- Billing currency
- Invoice identifiers and invoice details
- Billing account identifiers
- Confirmed billing-period boundaries
- Documented pricing definitions

## Important Limitation

This is an initial mapping proposal, not a claim of full FOCUS 1.0 compliance.
Mappings must be validated before transformation.
Missing source information must not be invented.


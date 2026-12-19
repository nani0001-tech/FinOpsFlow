# Day 8 – FOCUS Standardization Engine

## Objective
Create an initial FOCUS-based standardized representation of cloud billing data.

## Tasks Completed
1. Inspected the source dataset and project README.
2. Created FOCUS_MAPPING.md documenting source-to-FOCUS mappings.
3. Identified provisional and unsupported mappings.
4. Created src/standardize_focus.py.
5. Generated data/processed/focus_candidate.parquet.
6. Validated the transformed output.

## Validation Results
- Source records: 66,427
- Output records: 66,427
- Output columns: 10
- Total source cost: 926,159.01
- Date range: 2023-01-01 to 2024-06-30
- Missing SourceInstanceType values: 46,584

## Limitations
- The output is not fully FOCUS 1.0 compliant.
- Billing currency and invoice information are unavailable.
- Cost semantics are unverified.
- Some source-to-FOCUS mappings remain provisional.

## Output Files
- FOCUS_MAPPING.md
- src/standardize_focus.py
- data/processed/focus_candidate.parquet

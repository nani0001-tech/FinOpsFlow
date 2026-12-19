import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "cloud_cost.parquet"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "focus_candidate.parquet"


def main():
    print("Reading source billing data...")

    df = pd.read_parquet(INPUT_FILE)

    focus_df = pd.DataFrame({
        "ChargePeriodStart": pd.to_datetime(df["date"]),
        "ServiceName": df["service"],
        "RegionId": df["region"],
        "ResourceId": df["resource_id"],
        "ConsumedQuantity": df["usage_amount"],
        "SourceCost": df["cost"],
        "SourceUnitCost": df["unit_cost"],
        "SourceTeam": df["team"],
        "SourceEnvironment": df["environment"],
        "SourceInstanceType": df["instance_type"],
    })

    focus_df.to_parquet(OUTPUT_FILE, index=False)

    print("\nFOCUS candidate dataset created.")
    print("Output:", OUTPUT_FILE)
    print("Rows:", len(focus_df))
    print("Columns:", list(focus_df.columns))
    print("Note: This is not a fully FOCUS 1.0 compliant dataset.")


if __name__ == "__main__":
    main()


import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "data" / "raw" / "daily_active_users.csv"

teams = [
    "Platform-DevOps",
    "Engineering",
    "ML-Research",
    "Data-Analytics",
    "Marketing-Web"
]

dates = pd.date_range("2023-01-01", "2024-06-30", freq="D")

records = []

for date in dates:
    for index, team in enumerate(teams):
        dau = 1000 + (index * 500) + (date.day * 10)
        api_calls = dau * (20 + index * 5)

        records.append({
            "date": date.strftime("%Y-%m-%d"),
            "team": team,
            "dau": dau,
            "api_calls": api_calls
        })

df = pd.DataFrame(records)

df.to_csv(OUTPUT_FILE, index=False)

print("Synthetic DAU dataset created!")
print("Total records:", len(df))
print("Saved to:", OUTPUT_FILE)
print(df.head())


import os
import pandas as pd
import requests
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

ENV_PATH = BASE_DIR / ".env"
INPUT_PATH = BASE_DIR / "data" / "processed" / "cost_anomalies.csv"


def load_webhook_url():
    """Read webhook URL from the .env file."""
    if not ENV_PATH.exists():
        raise FileNotFoundError(".env file not found")

    for line in ENV_PATH.read_text().splitlines():
        line = line.strip()

        if line.startswith("WEBHOOK_URL="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")

    raise ValueError("WEBHOOK_URL not found in .env")


def send_alerts():
    webhook_url = load_webhook_url()

    if not webhook_url.startswith("https://"):
        raise ValueError("Invalid webhook URL")

    if not INPUT_PATH.exists():
        raise FileNotFoundError("Anomaly CSV file not found")

    anomalies = pd.read_csv(INPUT_PATH)

    if anomalies.empty:
        print("No anomalies found. No alerts sent.")
        return

    required_columns = [
        "usage_date",
        "daily_total_cost",
        "anomaly_label",
        "anomaly_score",
        "status"
    ]

    missing = set(required_columns) - set(anomalies.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    print("Total anomalies:", len(anomalies))

    successful = 0
    failed = 0

    for _, row in anomalies.iterrows():
        payload = {
            "event": "cloud_cost_anomaly",
            "usage_date": str(row["usage_date"]),
            "daily_total_cost": float(row["daily_total_cost"]),
            "anomaly_label": int(row["anomaly_label"]),
            "anomaly_score": float(row["anomaly_score"]),
            "status": str(row["status"])
        }

        try:
            response = requests.post(
                webhook_url,
                json=payload,
                timeout=10
            )

            response.raise_for_status()

            successful += 1
            print(
                f"Alert sent: {payload['usage_date']} "
                f"| Cost: {payload['daily_total_cost']}"
            )

        except requests.RequestException as error:
            failed += 1
            print(
                f"Alert failed for {payload['usage_date']}: {error}"
            )

    print("\nWebhook notification summary")
    print("Successful:", successful)
    print("Failed:", failed)


if __name__ == "__main__":
    send_alerts()

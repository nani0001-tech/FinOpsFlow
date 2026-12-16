# Day 5 - Webhook-Based Cloud Cost Anomaly Alerts

## Project
**FinOpsFlow - Cloud Cost Intelligence & Unit Economics Engine**

## Objective
Implement webhook-based notifications to send alerts whenever unusual cloud spending is detected by the Isolation Forest anomaly detection model.

## Tasks Completed

### 1. HTTP Request Setup
- Verified the Requests Python library.
- Installed version: 2.34.2.
- Used Requests to send HTTP POST requests.

### 2. Webhook Configuration
- Used Webhook.site as the webhook testing receiver.
- Created a `.env` configuration file.
- Stored the webhook URL in the environment configuration file.
- Updated `.gitignore` to exclude `.env` from Git tracking.

### 3. Existing Anomaly Detection Integration
- Reused the existing `cost_anomalies.csv` output.
- Read the following columns:
  - usage_date
  - daily_total_cost
  - anomaly_label
  - anomaly_score
  - status

### 4. Webhook Notification Script
Created:

`src/send_webhook_alerts.py`

Implemented:
- Webhook URL loading.
- Anomaly CSV reading.
- JSON payload generation.
- HTTP POST notifications.
- Request timeout handling.
- HTTP error handling.
- Successful and failed notification counts.

### 5. Webhook Testing
- Sent a test notification.
- Received HTTP status code 200.
- Verified successful delivery.

## Results

| Metric | Result |
|---|---:|
| Total anomalies | 7 |
| Successful notifications | 7 |
| Failed notifications | 0 |
| Delivery success rate | 100% |

## Files Created or Updated

- `src/send_webhook_alerts.py`
- `.env`
- `.gitignore`
- `DAY5_WORK.md`

## Day 5 Outcome

Successfully implemented and tested webhook-based cloud cost anomaly notifications. All seven detected high-cost anomalies were delivered to the webhook receiver without failures.

## Remaining Work
- Sankey visualization.
- Financial dashboard integration.
- Waterfall chart implementation.
- Further testing and integration.

## Conclusion

The FinOpsFlow anomaly detection pipeline now supports webhook-based notifications. Detected high-cost anomalies can be transmitted as JSON alerts to an external webhook receiver.

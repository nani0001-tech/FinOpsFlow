import duckdb
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"
ANOMALY_PATH = BASE_DIR / "data" / "processed" / "cost_anomalies.csv"

anomalies = pd.read_csv(ANOMALY_PATH)

con = duckdb.connect(str(DB_PATH), read_only=True)
con.register("anomaly_dates", anomalies)

query = """
SELECT
    CAST(c.date AS DATE) AS usage_date,
    c.service,
    ROUND(SUM(c.cost), 2) AS service_cost
FROM cloud_costs c
INNER JOIN anomaly_dates a
    ON CAST(c.date AS DATE) = CAST(a.usage_date AS DATE)
GROUP BY 1, 2
ORDER BY 1, service_cost DESC
"""

result = con.execute(query).df()

print("Service-level anomaly investigation")
print(result.to_string(index=False))

con.close()
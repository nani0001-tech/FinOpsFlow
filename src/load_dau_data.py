
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "data" / "processed" / "finopsflow.duckdb"
DAU_PATH = BASE_DIR / "data" / "raw" / "daily_active_users.csv"

con = duckdb.connect(str(DB_PATH))

# Load DAU CSV into DuckDB
con.execute(f"""
    CREATE OR REPLACE TABLE daily_usage AS
    SELECT *
    FROM read_csv_auto('{DAU_PATH.as_posix()}')
""")

# Verify imported data
result = con.execute("""
    SELECT COUNT(*) FROM daily_usage
""").fetchone()[0]

print("DAU data loaded successfully!")
print("Total DAU records:", result)

con.close()

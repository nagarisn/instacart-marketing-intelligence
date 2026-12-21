from pathlib import Path
import duckdb

DATA_DIR = Path("data/raw")
con = duckdb.connect()

for file in sorted(DATA_DIR.glob("*.csv")):
    print("\n" + "=" * 60)
    print(f"DATASET: {file.name}")
    print("=" * 60)

    data = con.read_csv(str(file))

    print(f"\nTotal rows: {data.count('*').fetchone()[0]:,}")

    print("\nColumn names and data types:")
    print(data.describe().df())

    print("\nFirst 5 records:")
    print(data.limit(5).df())

con.close()
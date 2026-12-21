import duckdb
from pathlib import Path

con = duckdb.connect()

# Load all six datasets
for file in Path("data/raw").glob("*.csv"):
    con.read_csv(str(file)).create_view(file.stem)

# Define relationships to validate
relationships = [
    ("order_products__prior", "orders", "order_id"),
    ("order_products__train", "orders", "order_id"),
    ("order_products__prior", "products", "product_id"),
    ("order_products__train", "products", "product_id"),
    ("products", "aisles", "aisle_id"),
    ("products", "departments", "department_id")
]

print("\n--- RELATIONSHIP VALIDATION ---")

for source, target, key in relationships:

    unmatched = con.execute(f"""
        SELECT COUNT(*)
        FROM {source} AS s
        LEFT JOIN {target} AS t
            ON s.{key} = t.{key}
        WHERE t.{key} IS NULL
    """).fetchone()[0]

    print(f"\n{source} -> {target}")
    print(f"Join key: {key}")
    print(f"Unmatched records: {unmatched:,}")

print("\n--- EVALUATION SET CONSISTENCY ---")

for dataset, expected in [
    ("order_products__prior", "prior"),
    ("order_products__train", "train")
]:

    print(con.execute(f"""
        SELECT
            '{dataset}' AS dataset,
            COUNT(*) AS mismatched_records
        FROM {dataset} AS op
        JOIN orders AS o
            ON op.order_id = o.order_id
        WHERE o.eval_set <> '{expected}'
    """).df().to_string(index=False))

con.close()
import duckdb
import tempfile

with tempfile.TemporaryDirectory() as temp_dir:

    con = duckdb.connect(config={
        "memory_limit": "2GB",
        "temp_directory": temp_dir
    })

    tables = {
        "products": "product_id",
        "aisles": "aisle_id",
        "departments": "department_id"
    }

    for table, key in tables.items():

        con.read_csv(
            f"data/raw/{table}.csv"
        ).create_view(table)

        print(f"\n--- {table.upper()} VALIDATION ---")

        print(con.execute(f"""
            SELECT
                COUNT(*) AS total_records,
                COUNT(DISTINCT {key}) AS unique_ids,
                COUNT(*) FILTER (
                    WHERE {key} IS NULL
                ) AS missing_ids
            FROM {table}
        """).df().to_string(index=False))

    for dataset in [
        "order_products__prior",
        "order_products__train"
    ]:

        con.read_csv(
            f"data/raw/{dataset}.csv"
        ).create_view(dataset)

        print(f"\n--- {dataset.upper()} VALIDATION ---")

        print(con.execute(f"""
            SELECT
                COUNT(*) AS total_records,
                COUNT(*) FILTER (
                    WHERE order_id IS NULL
                    OR product_id IS NULL
                    OR add_to_cart_order IS NULL
                    OR reordered IS NULL
                ) AS records_with_missing_values,
                COUNT(*) FILTER (
                    WHERE reordered NOT IN (0, 1)
                ) AS invalid_reorder_values,
                COUNT(*) FILTER (
                    WHERE add_to_cart_order < 1
                ) AS invalid_cart_positions
            FROM {dataset}
        """).df().to_string(index=False))

        print("\nDuplicate order-product records:")

        print(con.execute(f"""
            SELECT COALESCE(SUM(n - 1), 0) AS duplicates
            FROM (
                SELECT COUNT(*) AS n
                FROM {dataset}
                GROUP BY order_id, product_id
                HAVING COUNT(*) > 1
            )
        """).df().to_string(index=False))

    con.close()
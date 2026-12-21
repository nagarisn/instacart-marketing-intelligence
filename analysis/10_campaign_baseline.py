import duckdb
import pandas as pd

con = duckdb.connect()

for table in [
    "orders",
    "products",
    "order_products__prior",
    "order_products__train"
]:
    con.read_csv(
        f"data/raw/{table}.csv"
    ).create_view(table)

def get_product_id(name):
    results = con.execute("""
        SELECT product_id
        FROM products
        WHERE product_name = ?
    """, [name]).fetchall()

    if len(results) != 1:
        raise ValueError(f"Check product name: {name}")

    return results[0][0]

grapefruit_id = get_product_id("Sparkling Water Grapefruit")
lime_id = get_product_id("Lime Sparkling Water")

results = []

for dataset in ["prior", "train"]:

    summary = con.execute(f"""
        WITH positions AS (
            SELECT
                order_id,
                MIN(add_to_cart_order) FILTER (
                    WHERE product_id = {grapefruit_id}
                ) AS grapefruit_position,
                MIN(add_to_cart_order) FILTER (
                    WHERE product_id = {lime_id}
                ) AS lime_position
            FROM order_products__{dataset}
            WHERE product_id IN ({grapefruit_id}, {lime_id})
            GROUP BY order_id
        )

        SELECT
            '{dataset}' AS dataset,
            COUNT(*) AS eligible_orders,
            COUNT(DISTINCT o.user_id) AS eligible_customers,
            COUNT(*) FILTER (
                WHERE lime_position IS NOT NULL
            ) AS lime_added_later,
            COUNT(*) FILTER (
                WHERE lime_position IS NULL
            ) AS lime_not_added
        FROM positions AS p
        JOIN orders AS o
            ON p.order_id = o.order_id
        WHERE grapefruit_position IS NOT NULL
            AND (
                lime_position IS NULL
                OR lime_position > grapefruit_position
            )
    """).df()

    results.append(summary)

campaign_baseline = pd.concat(results, ignore_index=True)

campaign_baseline.to_csv(
    "data/processed/campaign_baseline.csv",
    index=False
)

print(campaign_baseline.to_string(index=False))

con.close()
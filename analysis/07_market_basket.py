import duckdb

con = duckdb.connect()

con.read_csv(
    "data/raw/order_products__prior.csv"
).create_view("prior_products")

con.read_csv(
    "data/raw/products.csv"
).create_view("products")

# Select the 100 most purchased products
con.execute("""
    CREATE TEMP TABLE top_products AS
    SELECT
        product_id,
        COUNT(*) AS product_orders
    FROM prior_products
    GROUP BY product_id
    ORDER BY product_orders DESC, product_id
    LIMIT 100
""")

# Extract these products from historical orders
con.execute("""
    CREATE TEMP TABLE basket_items AS
    SELECT op.order_id, op.product_id
    FROM prior_products AS op
    JOIN top_products AS tp
        ON op.product_id = tp.product_id
""")

# Identify products purchased together
pair_summary = con.execute("""
    WITH pairs AS (
        SELECT
            a.product_id AS product_a_id,
            b.product_id AS product_b_id,
            COUNT(*) AS pair_orders
        FROM basket_items AS a
        JOIN basket_items AS b
            ON a.order_id = b.order_id
            AND a.product_id < b.product_id
        GROUP BY a.product_id, b.product_id
    )
    SELECT
        pa.product_name AS product_a,
        pb.product_name AS product_b,
        ta.product_orders AS orders_with_a,
        tb.product_orders AS orders_with_b,
        p.pair_orders
    FROM pairs AS p
    JOIN products AS pa
        ON p.product_a_id = pa.product_id
    JOIN products AS pb
        ON p.product_b_id = pb.product_id
    JOIN top_products AS ta
        ON p.product_a_id = ta.product_id
    JOIN top_products AS tb
        ON p.product_b_id = tb.product_id
    ORDER BY pair_orders DESC
""").df()

pair_summary.to_csv(
    "data/processed/product_pairs.csv",
    index=False
)

print("\n--- MARKET BASKET PRODUCT PAIRS ---")
print(pair_summary.head(10).to_string(index=False))
print(f"\nTotal product pairs: {len(pair_summary):,}")

con.close()
import duckdb

con = duckdb.connect()

con.read_csv(
    "data/raw/orders.csv"
).create_view("orders")

con.read_csv(
    "data/raw/order_products__prior.csv"
).create_view("prior_products")

customer_profiles = con.execute("""
    WITH basket_details AS (
        SELECT
            order_id,
            COUNT(*) AS basket_size,
            SUM(reordered) AS reordered_items
        FROM prior_products
        GROUP BY order_id
    )

    SELECT
        o.user_id,
        COUNT(*) AS total_orders,
        COUNT(o.days_since_prior_order) AS valid_intervals,
        SUM(o.days_since_prior_order) AS total_gap_days,
        SUM(POWER(o.days_since_prior_order, 2)) AS squared_gap_sum,
        COUNT(*) FILTER (
            WHERE o.days_since_prior_order = 30
        ) AS capped_intervals,
        COUNT(b.order_id) AS observed_baskets,
        SUM(b.basket_size) AS total_products,
        SUM(b.reordered_items) AS total_reorders
    FROM orders AS o
    LEFT JOIN basket_details AS b
        ON o.order_id = b.order_id
    WHERE o.eval_set = 'prior'
    GROUP BY o.user_id
    ORDER BY o.user_id
""").df()

customer_profiles.to_csv(
    "data/processed/customer_profiles.csv",
    index=False
)

print("\n--- CUSTOMER PROFILES ---")
print(customer_profiles.head(10).to_string(index=False))
print(f"\nTotal customers: {len(customer_profiles):,}")

con.close()
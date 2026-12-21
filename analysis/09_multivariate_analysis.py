import duckdb

con = duckdb.connect()

con.read_csv(
    "data/raw/orders.csv"
).create_view("orders")

con.read_csv(
    "data/raw/order_products__prior.csv"
).create_view("prior_products")

regression_data = con.execute("""
    WITH sampled_orders AS (
        SELECT
            order_id,
            user_id,
            order_number,
            order_dow,
            CAST(order_hour_of_day AS INTEGER) AS order_hour,
            days_since_prior_order
        FROM orders
        WHERE eval_set = 'prior'
            AND order_number > 1
            AND days_since_prior_order IS NOT NULL

        QUALIFY ROW_NUMBER() OVER (
            PARTITION BY user_id
            ORDER BY HASH(order_id, 42), order_id
        ) = 1

        ORDER BY HASH(user_id, 42), user_id
        LIMIT 30000
    )

    SELECT
        s.user_id,
        s.order_id,
        s.order_number,
        s.order_dow,
        s.order_hour,
        s.days_since_prior_order,
        COUNT(*) AS basket_size
    FROM sampled_orders AS s
    JOIN prior_products AS p
        ON s.order_id = p.order_id
    GROUP BY ALL
    ORDER BY s.user_id
""").df()

regression_data.to_csv(
    "data/processed/basket_regression.csv",
    index=False
)

print(regression_data.head(10).to_string(index=False))
print(f"\nTotal observations: {len(regression_data):,}")

con.close()
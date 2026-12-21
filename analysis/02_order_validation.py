import duckdb

con = duckdb.connect()

con.read_csv("data/raw/orders.csv").create_view("orders")

print("\n--- ORDER OVERVIEW ---")

print(con.execute("""
    SELECT
        COUNT(*) AS total_orders,
        COUNT(DISTINCT order_id) AS unique_orders,
        COUNT(DISTINCT user_id) AS total_customers,
        MIN(order_number) AS minimum_order_number,
        MAX(order_number) AS maximum_order_number
    FROM orders
""").df().to_string(index=False))

print("\n--- EVALUATION SET DISTRIBUTION ---")

print(con.execute("""
    SELECT
        eval_set,
        COUNT(*) AS orders,
        COUNT(DISTINCT user_id) AS customers
    FROM orders
    GROUP BY eval_set
""").df().to_string(index=False))

print("\n--- MISSING VALUES ---")

print(con.execute("""
    SELECT
        COUNT(*) FILTER (
            WHERE days_since_prior_order IS NULL
        ) AS missing_gaps,
        COUNT(*) FILTER (
            WHERE order_number = 1
        ) AS first_orders,
        COUNT(*) FILTER (
            WHERE order_number > 1
            AND days_since_prior_order IS NULL
        ) AS unexpected_missing_gaps
    FROM orders
""").df().to_string(index=False))

print("\n--- DATASET LIMITATIONS ---")

print(con.execute("""
    SELECT
        COUNT(*) FILTER (
            WHERE days_since_prior_order = 30
        ) AS capped_order_gaps,
        COUNT(DISTINCT user_id) FILTER (
            WHERE order_number = 100
        ) AS customers_reaching_order_limit
    FROM orders
""").df().to_string(index=False))

con.close()
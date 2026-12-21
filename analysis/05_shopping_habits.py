import duckdb

con = duckdb.connect()

con.read_csv("data/raw/orders.csv").create_view("orders")

day_summary = con.execute("""
    SELECT
        order_dow AS day_code,
        COUNT(*) AS total_orders
    FROM orders
    WHERE eval_set = 'prior'
    GROUP BY order_dow
    ORDER BY order_dow
""").df()

day_summary.to_csv(
    "data/processed/shopping_day_counts.csv",
    index=False
)

print(day_summary.to_string(index=False))

hour_summary = con.execute("""
    SELECT
        CAST(order_hour_of_day AS INTEGER) AS hour,
        COUNT(*) AS total_orders
    FROM orders
    WHERE eval_set = 'prior'
    GROUP BY hour
    ORDER BY hour
""").df()

hour_summary.to_csv(
    "data/processed/shopping_hour_counts.csv",
    index=False
)

print("\n--- SHOPPING PATTERNS BY HOUR ---")
print(hour_summary.to_string(index=False))

gap_summary = con.execute("""
    SELECT
        CAST(days_since_prior_order AS INTEGER) AS days_between_orders,
        COUNT(*) AS total_orders
    FROM orders
    WHERE eval_set = 'prior'
        AND days_since_prior_order IS NOT NULL
    GROUP BY days_between_orders
    ORDER BY days_between_orders
""").df()

gap_summary.to_csv(
    "data/processed/shopping_gap_counts.csv",
    index=False
)

print("\n--- DAYS BETWEEN CONSECUTIVE ORDERS ---")
print(gap_summary.to_string(index=False))

customer_summary = con.execute("""
    SELECT
        user_id,
        COUNT(*) AS total_prior_orders,
        COUNT(days_since_prior_order) AS valid_intervals,
        SUM(days_since_prior_order) AS total_recorded_gap_days,
        COUNT(*) FILTER (
            WHERE days_since_prior_order = 30
        ) AS capped_intervals
    FROM orders
    WHERE eval_set = 'prior'
    GROUP BY user_id
    ORDER BY user_id
""").df()

customer_summary.to_csv(
    "data/processed/customer_shopping_frequency.csv",
    index=False
)

print("\n--- CUSTOMER SHOPPING FREQUENCY ---")
print(customer_summary.head(10).to_string(index=False))
print(f"\nTotal customers: {len(customer_summary):,}")

habit_summary = con.execute("""
    WITH eligible_customers AS (
        SELECT user_id
        FROM orders
        WHERE eval_set = 'prior'
        GROUP BY user_id
        HAVING MAX(order_number) >= 20
    )

    SELECT
        o.user_id,

        SUM(days_since_prior_order) FILTER (
            WHERE order_number BETWEEN 2 AND 5
        ) AS early_gap_days,

        COUNT(days_since_prior_order) FILTER (
            WHERE order_number BETWEEN 2 AND 5
        ) AS early_intervals,

        SUM(days_since_prior_order) FILTER (
            WHERE order_number BETWEEN 17 AND 20
        ) AS later_gap_days,

        COUNT(days_since_prior_order) FILTER (
            WHERE order_number BETWEEN 17 AND 20
        ) AS later_intervals,

        COUNT(*) FILTER (
            WHERE order_number BETWEEN 2 AND 5
            AND days_since_prior_order = 30
        ) AS early_capped_intervals,

        COUNT(*) FILTER (
            WHERE order_number BETWEEN 17 AND 20
            AND days_since_prior_order = 30
        ) AS later_capped_intervals

    FROM orders AS o
    JOIN eligible_customers AS e
        ON o.user_id = e.user_id
    WHERE o.eval_set = 'prior'
    GROUP BY o.user_id
    ORDER BY o.user_id
""").df()

habit_summary.to_csv(
    "data/processed/customer_habit_development.csv",
    index=False
)

print("\n--- CUSTOMER HABIT DEVELOPMENT ---")
print(habit_summary.head(10).to_string(index=False))
print(f"\nEligible customers: {len(habit_summary):,}")

con.close()
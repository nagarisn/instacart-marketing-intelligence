import duckdb

con = duckdb.connect()

con.read_csv(
    "data/raw/order_products__prior.csv"
).create_view("prior_products")

reorder_summary = con.execute("""
    SELECT
        reordered,
        COUNT(*) AS total_product_records
    FROM prior_products
    GROUP BY reordered
    ORDER BY reordered
""").df()

reorder_summary.to_csv(
    "data/processed/overall_reorder_counts.csv",
    index=False
)

print("\n--- OVERALL REORDER COUNTS ---")
print(reorder_summary.to_string(index=False))

con.read_csv(
    "data/raw/products.csv"
).create_view("products")

con.read_csv(
    "data/raw/departments.csv"
).create_view("departments")

department_summary = con.execute("""
    SELECT
        d.department_id,
        d.department,
        COUNT(*) AS total_product_records,
        SUM(op.reordered) AS reordered_records
    FROM prior_products AS op
    JOIN products AS p
        ON op.product_id = p.product_id
    JOIN departments AS d
        ON p.department_id = d.department_id
    GROUP BY d.department_id, d.department
    ORDER BY d.department_id
""").df()

department_summary.to_csv(
    "data/processed/department_loyalty.csv",
    index=False
)

print("\n--- DEPARTMENT-LEVEL LOYALTY ---")
print(department_summary.to_string(index=False))

con.read_csv(
    "data/raw/aisles.csv"
).create_view("aisles")

aisle_summary = con.execute("""
    SELECT
        a.aisle_id,
        a.aisle,
        d.department,
        COUNT(*) AS total_product_records,
        SUM(op.reordered) AS reordered_records
    FROM prior_products AS op
    JOIN products AS p
        ON op.product_id = p.product_id
    JOIN aisles AS a
        ON p.aisle_id = a.aisle_id
    JOIN departments AS d
        ON p.department_id = d.department_id
    GROUP BY a.aisle_id, a.aisle, d.department
    ORDER BY a.aisle_id
""").df()

aisle_summary.to_csv(
    "data/processed/aisle_loyalty.csv",
    index=False
)

print("\n--- AISLE-LEVEL LOYALTY ---")
print(aisle_summary.head(10).to_string(index=False))
print(f"\nTotal aisles: {len(aisle_summary):,}")

product_summary = con.execute("""
    SELECT
        p.product_id,
        p.product_name,
        a.aisle,
        d.department,
        COUNT(*) AS total_product_records,
        SUM(op.reordered) AS reordered_records
    FROM prior_products AS op
    JOIN products AS p
        ON op.product_id = p.product_id
    JOIN aisles AS a
        ON p.aisle_id = a.aisle_id
    JOIN departments AS d
        ON p.department_id = d.department_id
    GROUP BY
        p.product_id,
        p.product_name,
        a.aisle,
        d.department
    ORDER BY p.product_id
""").df()

product_summary.to_csv(
    "data/processed/product_loyalty.csv",
    index=False
)

print("\n--- INDIVIDUAL PRODUCT LOYALTY ---")
print(product_summary.head(10).to_string(index=False))
print(f"\nTotal products: {len(product_summary):,}")

con.read_csv(
    "data/raw/orders.csv"
).create_view("orders")

cart_summary = con.execute("""
    WITH basket_positions AS (
        SELECT
            order_id,
            ARG_MIN(reordered, add_to_cart_order)
                AS first_product_reordered,
            ARG_MAX(reordered, add_to_cart_order)
                AS last_product_reordered
        FROM prior_products
        GROUP BY order_id
        HAVING COUNT(*) >= 2
            AND COUNT(DISTINCT add_to_cart_order) = COUNT(*)
    )

    SELECT
        o.user_id,
        COUNT(*) AS eligible_orders,
        SUM(b.first_product_reordered) AS first_reorders,
        SUM(b.last_product_reordered) AS last_reorders
    FROM basket_positions AS b
    JOIN orders AS o
        ON b.order_id = o.order_id
    GROUP BY o.user_id
    ORDER BY o.user_id
""").df()

cart_summary.to_csv(
    "data/processed/cart_position_loyalty.csv",
    index=False
)

print("\n--- CART POSITION AND LOYALTY ---")
print(cart_summary.head(10).to_string(index=False))
print(f"\nTotal eligible customers: {len(cart_summary):,}")

con.close()
import sqlite3

conn = sqlite3.connect("ecom.db")

query = """
SELECT
    u.name,
    u.email,
    o.order_id,
    p.product_name,
    o.order_date,
    pay.payment_method,
    rev.rating
FROM
    users u
    JOIN orders o ON u.user_id = o.user_id
    JOIN products p ON o.product_id = p.product_id
    JOIN payments pay ON o.order_id = pay.order_id
    LEFT JOIN reviews rev ON u.user_id = rev.user_id AND p.product_id = rev.product_id
LIMIT 10;
"""

results = conn.execute(query).fetchall()
for row in results:
    print(row)

conn.close()

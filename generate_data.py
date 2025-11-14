from faker import Faker
import pandas as pd
import random

fake = Faker()

# Users table
users = []
for i in range(1, 101):
    users.append({
        "user_id": i,
        "name": fake.name(),
        "email": fake.email()
    })
pd.DataFrame(users).to_csv("users.csv", index=False)

# Products table
products = []
for i in range(1, 51):
    products.append({
        "product_id": i,
        "product_name": fake.word().capitalize(),
        "category": fake.word(),
        "price": round(random.uniform(10, 5000), 2)
    })
pd.DataFrame(products).to_csv("products.csv", index=False)

# Orders table
orders = []
for i in range(1, 151):
    orders.append({
        "order_id": i,
        "user_id": random.choice(users)["user_id"],
        "product_id": random.choice(products)["product_id"],
        "order_date": fake.date_this_year()
    })
pd.DataFrame(orders).to_csv("orders.csv", index=False)

# Payments table
payments = []
for i in range(1, 151):
    payments.append({
        "payment_id": i,
        "order_id": i,
        "amount": round(random.uniform(10, 5000), 2),
        "payment_method": random.choice(["card", "upi", "cod", "wallet"])
    })
pd.DataFrame(payments).to_csv("payments.csv", index=False)

# Reviews table
reviews = []
for i in range(1, 101):
    reviews.append({
        "review_id": i,
        "user_id": random.choice(users)["user_id"],
        "product_id": random.choice(products)["product_id"],
        "rating": random.randint(1, 5),
        "comment": fake.sentence()
    })
pd.DataFrame(reviews).to_csv("reviews.csv", index=False)

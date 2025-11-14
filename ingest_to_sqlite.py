import sqlite3
import pandas as pd

conn = sqlite3.connect("ecom.db")

# Ingest each CSV to respective table
pd.read_csv("users.csv").to_sql("users", conn, if_exists="replace", index=False)
pd.read_csv("products.csv").to_sql("products", conn, if_exists="replace", index=False)
pd.read_csv("orders.csv").to_sql("orders", conn, if_exists="replace", index=False)
pd.read_csv("payments.csv").to_sql("payments", conn, if_exists="replace", index=False)
pd.read_csv("reviews.csv").to_sql("reviews", conn, if_exists="replace", index=False)

conn.close()

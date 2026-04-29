import sqlite3
import pandas as pd

# connect to database (creates file if not exists)
conn = sqlite3.connect("ecommerce.db")

# load csv files from raw_data folder
customers = pd.read_csv("raw_data/olist_customers_dataset.csv")
orders = pd.read_csv("raw_data/olist_orders_dataset.csv")
order_items = pd.read_csv("raw_data/olist_order_items_dataset.csv")
products = pd.read_csv("raw_data/olist_products_dataset.csv")

# select useful columns
customers = customers[
    ["customer_id", "customer_unique_id", "customer_city", "customer_state"]
]

orders = orders[
    [
        "order_id",
        "customer_id",
        "order_status",
        "order_purchase_timestamp",
        "order_delivered_customer_date",
    ]
]

order_items = order_items[
    ["order_id", "product_id", "price", "freight_value"]
]

products = products[
    ["product_id", "product_category_name"]
]

# write to sqlite
customers.to_sql("customers", conn, if_exists="replace", index=False)
orders.to_sql("orders", conn, if_exists="replace", index=False)
order_items.to_sql("order_items", conn, if_exists="replace", index=False)
products.to_sql("products", conn, if_exists="replace", index=False)

conn.close()

print("ecommerce.db created with tables: customers, orders, order_items, products")
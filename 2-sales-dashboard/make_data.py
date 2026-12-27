"""Creates a practice (synthetic) shop database: sales.db (SQLite, comes with Python)."""
import sqlite3
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

products = pd.DataFrame({
    "product_id": range(1, 9),
    "name": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Printer", "USB Drive", "Webcam"],
    "category": ["Computers", "Accessories", "Accessories", "Computers",
                 "Audio", "Office", "Accessories", "Accessories"],
    "price": [95000, 1200, 2500, 32000, 4500, 28000, 1500, 6000],
})

n = 3000
dates = pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D")
sales = pd.DataFrame({
    "sale_id": range(1, n + 1),
    "sale_date": dates.strftime("%Y-%m-%d"),
    "product_id": rng.choice(products["product_id"], n, p=[.08, .25, .18, .10, .14, .05, .14, .06]),
    "city": rng.choice(["Lahore", "Karachi", "Islamabad", "Multan"], n, p=[.4, .3, .2, .1]),
    "quantity": rng.integers(1, 5, n),
})

with sqlite3.connect("sales.db") as con:
    products.to_sql("products", con, index=False, if_exists="replace")
    sales.to_sql("sales", con, index=False, if_exists="replace")
print("sales.db created with", len(sales), "sales")

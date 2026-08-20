import sqlite3

# connect to the database
# if shop.db doesnt exist thsi file creates it automatically.

connection = sqlite3.connect('shop.db')

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    price INTEGER NOT NULL

)
""")
products_log=[
     ("P001", "Classic White T-Shirt", "T-Shirt", 850),
    ("P002", "Oversized Black T-Shirt", "T-Shirt", 1200),
    ("P003", "Blue Denim Jeans", "Jeans", 2500),
    ("P004", "Black Cargo Pants", "Pants", 2200),
    ("P005", "Beige Hoodie", "Hoodie", 2800),
    ("P006", "Pink Cropped Hoodie", "Hoodie", 2600),
    ("P007", "Floral Summer Dress", "Dress", 2400),
    ("P008", "Black Bodycon Dress", "Dress", 2700),
    ("P009", "Brown Oversized Shirt", "Shirt", 1800),
    ("P010", "Cream Knit Sweater", "Sweater", 2300)
]

cursor.executemany("""
INSERT OR IGNORE INTO products
(product_id, product_name,category,price)
VALUES(?,?,?,?)
""",products_log)

connection.commit()

cursor.execute("SELECT * FROM products")
rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()
print("Database is created successfully!")

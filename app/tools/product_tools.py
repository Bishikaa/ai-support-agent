import sqlite3
import os 

DB_PATH = os.path.join(os.path.dirname(__file__), "..","database" , "database.db")

def query_price(product_name :str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    query = """
        SELECT product_id,product_name,category,price
        FROM products
        WHERE product_name LIKE ?
    """

    cursor.execute(query, (f"%{product_name}%",))
    rows = cursor.fetchall()
    conn.close()

    if len(rows) == 0:
        return {"status" : "not_found"}

    products = []
    for r in rows:
        product = {
            "product_id" : r[0],
            "product_name" : r[1],
            "category" : r[2],
            "price" : r[3]
        }

        products.append(product)

    if len(products) == 1 :
        return {"status" : "single_match" , "product" : products[0]}
    else:
        return {"status" : "multiple_matches", "products" : products}


if __name__ == "__main__":
    print(query_price("hoodie"))
    print(query_price("white"))
    print(query_price("shoes"))


  



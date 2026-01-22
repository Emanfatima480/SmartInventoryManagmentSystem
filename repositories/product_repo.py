from database.init_db import get_connection
from models.product import Product

class ProductRepository:
    def add_product(self, product):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO products (name, category, price) VALUES (%s,%s,%s)",
            (product.name, product.category, product.price)
        )
        conn.commit()
        product_id=cursor.lastrowid
        conn.close()
        return product_id
    

       
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()
        conn.close()
        return [Product(*row) for row in rows]

    def get_by_id(self, product_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products WHERE product_id= %s", (product_id,))
        row = cursor.fetchone()
        conn.close()
        return Product(*row) if row else None

    def get_by_name(self, name):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products WHERE name LIKE %s", ('%' + name + '%',))
        rows = cursor.fetchall()
        conn.close()
        return [Product(*row) for row in rows]

    def update(self, product):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE products SET name= %s, category= %s, price= %s WHERE product_id= %s",
            (product.name, product.category, product.price, product.product_id)
        )
        conn.commit()
        conn.close()

    def delete(self, product_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE id= %s", (product_id,))
        conn.commit()
        conn.close()

    def add_products_bulk(self, products):
        conn = get_connection()
        cursor = conn.cursor()

        data = [
            (p.name, p.category, p.price)
            for p in products
        ]

        cursor.executemany(
            """
            INSERT INTO products (name, category, price)
            VALUES (%s, %s, %s)
            """,
            data
        )

        conn.commit()
        conn.close()

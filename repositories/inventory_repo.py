from models.stock import Inventory
from database.db_connection import get_connection

class InventoryRepository():
     
    def create_stock(self,product_id: int):
        conn= get_connection()
        cursor= conn.cursor()
        cursor.execute("""
            INSERT INTO inventory (product_id, quantity)
            VALUES (%s, 0)
            ON CONFLICT (product_id) DO NOTHING
            """, (product_id,)
            )

        conn.commit()
        conn.close()
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                p.product_id,
                p.name,
                COALESCE(i.quantity, 0)
            FROM products p
            LEFT JOIN inventory i
            ON p.product_id = i.product_id
        """)

        rows = cursor.fetchall()
        conn.close()
        return rows



    def get_by_product_id(self,product_id: int):
        conn=get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT product_id, quantity
            FROM inventory
            WHERE product_id = %s
            """,
            (product_id,) )

        row = cursor.fetchone()
        conn.close()

        return Inventory(*row) if row else None

    def update_quantity(self, product_id: int, quantity: int):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE inventory
            SET quantity = %s
            WHERE product_id = %s
            """,
            (quantity, product_id)
        )

        conn.commit()
        conn.close()




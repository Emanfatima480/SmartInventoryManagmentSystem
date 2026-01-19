from repositories.inventory_repo import InventoryRepository
from repositories.order_repo import OrderRepository
from repositories.product_repo import ProductRepository
from services.inventory_services import InventoryService
from database.db_connection import get_connection

class OrderService:
    def __init__(self):
        self.order_repo = OrderRepository()
        self.product_repo = ProductRepository()
        self.inventory_repo = InventoryRepository()
        self.inventory_service = InventoryService()
   #creating orders
    def create_order(self, items):
        conn = get_connection()
        cursor = conn.cursor()

        try:
            # START TRANSACTION
            conn.execute("BEGIN")

            total_amount = 0

            #  Validate stock & calculate total
            for item in items:
                product_id = item["product_id"]
                quantity = item["quantity"]

                product = self.product_repo.get_by_id(product_id)
                if not product:
                    raise Exception(f"Product {product_id} not found")

                stock=self.inventory_service.get_stock(product_id)
                if not stock:
                    raise Exception(f"No stock found for product ID {product_id}")

                if stock.quantity < quantity:
                    raise Exception(f"Insufficient stock for product ID {product_id}")

                total_amount += product.price * quantity

            #  Create order
            cursor.execute("""
                INSERT INTO orders (created_at, total_amount)
                VALUES (datetime('now'), ?)
            """, (total_amount,))
            order_id = cursor.lastrowid

            #  Create order items + deduct stock
            for item in items:
                product_id = item["product_id"]
                quantity = item["quantity"]

                product = self.product_repo.get_by_id(product_id)

                cursor.execute("""
                    INSERT INTO order_items (order_id, product_id, quantity, price)
                    VALUES (?, ?, ?, ?)
                """, (order_id, product_id, quantity, product.price))

                # Deduct stock
                cursor.execute("""
                    UPDATE inventory
                    SET quantity = quantity - ?
                    WHERE product_id = ?
                    """, (quantity, product_id)
                )


            #COMMIT TRANSACTION
            conn.commit()
            return order_id

        except Exception as e:
            # ROLLBACK 
            conn.rollback()
            raise e

        finally:
            conn.close()

    # get order by id        
    def get_order(self, order_id: int):
        order = self.order_repo.get_order_by_id(order_id)
        if not order:
            raise ValueError("Order not found")

        items = self.order_repo.get_order_items(order_id)
        return order, items


        # all orders
    def list_orders(self):
        return self.order_repo.get_all_orders()

# cancel order

    def cancel_order(self, order_id: int):
        conn = get_connection()
        try:
            cursor = conn.cursor() 
            cursor.execute(
                "SELECT status FROM orders WHERE id = ?",
                (order_id,)
            )
            row = cursor.fetchone()

            if not row:
                raise ValueError("Order not found")

            if row[0] == "CANCELLED":
                raise ValueError("Order already cancelled")

            # Fetch order items
            cursor.execute(
                """
                SELECT product_id, quantity
                FROM order_items
                WHERE order_id = ?
                """,
                (order_id,)
            )
            items = cursor.fetchall()

            # Restore inventory
            for product_id, quantity in items:
                cursor.execute(
                    """
                    UPDATE inventory
                    SET quantity = quantity + ?
                    WHERE product_id = ?
                    """,
                    (quantity, product_id)
                )

            # Mark order as cancelled
            cursor.execute(
                """
                UPDATE orders
                SET status = 'CANCELLED'
                WHERE id = ?
                """,
                (order_id,)
            )

            conn.commit()
            return True

        except Exception as e:
            conn.rollback()
            raise e

        finally:
            conn.close()

    def get_order_by_id(self, order_id):
        return self.order_repo.get_order_by_id(order_id) 





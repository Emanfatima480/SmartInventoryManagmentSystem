from database.db_connection import get_connection
from ..models.order import Order
class OrderRepository:
    def add_order(self,order):
        conn=get_connection()
        cursor=conn.cursor()
        cursor.execute("""insert into orders(product_id,quantity,order_date,status)values(?,?,?,?)""",(order.product_id,order.quantity,order.order_date,order.order_status))
        conn.commit()
        conn.close()
    def get_all(self):
        conn=get_connection()
        cursor=conn.cursor()
        cursor.execute("select * from orders")
        rows=cursor.fetchall()
        conn.close()
        return [Order(*row)for row in rows]
    def get_by_id(self,order_id):
        conn=get_connection()
        cursor=conn.cursor()
        cursor.execute("select * from orders where order_id=?",(order_id,))
        row=cursor.fetchone()
        conn.close()
        return Order(*row) if row else None
    def cancle(self,order_id):
        conn=get_connection()
        cursor=conn.cursor()
        cursor.execute("update orders set status = 'cancelled' where order_id=?",(order_id,))
        conn.commit()
        conn.close()
    

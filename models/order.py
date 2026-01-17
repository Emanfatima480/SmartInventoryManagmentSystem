class Order:
    def __init__(self,order_id,product_id,quantity,order_date,status):
        self.order_id=order_id
        self.product_id=product_id
        self.quantity=quantity
        self.order_date=order_date
        self.status=status
    def display(self):
        print(f"Order_ID:{self.order_id}")
        print(f"Product_ID:{self.product_id}")
        print(f"Quantity:{self.quantity}")
        print(f"Order_Date:{self.order_date}")
        print(f"Status:{self.status}")
            

        
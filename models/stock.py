class Inventory:
    def __init__(self,product_id:int,quantity:int):
        self.product_id=product_id
        self.quantity=quantity
    def displayinfo(self):
        print(f"ID: {self.product_id}")
        print(f"Quantity: {self.quantity}")
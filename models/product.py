class Product:
    def __init__(self,product_id,name,category,price):
        self.product_id=product_id
        self.name=name
        self.category=category
        self.price=price


    def displayinfo(self):
        print("\nID || Name || Category || Price")
        print(f"{self.product_id} || {self.name} || {self.category} || {self.price}")
        print("------------------------------------")

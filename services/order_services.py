from ..repositories.order_repo import OrderRepository
from datetime import datetime
from repositories.product_repo import ProductRepository
from ..models.order import Order

class Ordermanager:
    def __init__(self):
        self.product_repo=ProductRepository()
        self.repo=OrderRepository()
    def place_order(self,product_id,quantity):
        product=self.product_repo.get_by_id(product_id)

                                            
        

        

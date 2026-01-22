from repositories.product_repo import ProductRepository
from services.inventory_services import InventoryService
from repositories.inventory_repo import InventoryRepository
class ProductManager:
    def __init__(self):
        self.repo =ProductRepository()
        self.inventory_service = InventoryService()

    def add_product(self, product):
        product_id=self.repo.add_product(product)
        # creating stock after adding product
        self.inventory_service.ensure_stock_exists(product_id)
        return product_id

    def view_product(self):
        return self.repo.get_all()

    def find_productby_id(self, product_id):
        return self.repo.get_by_id(product_id)

    def find_productby_name(self, name):
        return self.repo.get_by_name(name)
    def update_product(self, product):
        if not self.repo.get_by_id(product.product_id):
            raise ValueError("Product not found")
        self.repo.update(product)
        return True
    

    def delete_product(self, product_id):
        if not self.repo.get_by_id(product_id):
            raise ValueError("Product not found")
        self.repo.delete(product_id)
        return True

    def add_multiple_products(self, products):
        self.repo.add_products_bulk(products)

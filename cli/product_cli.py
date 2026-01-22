from services.product_services import ProductManager
from models.product import Product

class ProductCLI:
    def __init__(self):
        self.service = ProductManager()

    def product_menu(self):
        print(" ====== Inventory Menu ======= ")

        while True:
            print("""
1. Add Product
2. View Products
3. View Product by ID
4. View Product by Name
5. Update Product
6. Delete Product
7. Add Multiple Products
8. Exit
""")
            choice = input("Enter your choice: ")

            if choice == "1":
                try:
                    name = input("Enter Product Name: ")
                    category = input("Enter Product Category: ")
                    price = float(input("Enter Product Price: "))
                    product = Product(None, name, category, price)
                    self.service.add_product(product)
                except ValueError:
                    print("-------Invalid input! Price should be a number----------")
            elif choice == "2":
                products = self.service.view_product()
                if not products:
                   print("No product available.")
                else:
                    for p in products:
                        p.displayinfo()
            elif choice == "3":
                product_id = int(input("Enter Product ID: "))
                product = self.service.find_productby_id(product_id)
                if product:
                    product.displayinfo()
                else:
                    print("Product not found.")
            elif choice == "4":
                name = input("Enter name of product: ")
                products = self.service.find_productby_name(name)
                if not products:
                    print("Product not found.")
                else:
                    for p in products:
                        p.displayinfo()  
            elif choice == "5":
                product_id = int(input("Enter Product ID to update: "))
                product = self.service.find_productby_id(product_id)
                if not product:
                    print("Product not found")
                    return

                name = input("New Name: ") or product.name
                category = input("New Category: ") or product.category
                price = input("New Price: ")

                product.name = name
                product.category = category
                product.price = float(price) if price else product.price

                self.service.update_product(product)
                print("Product updated successfully.")         
            elif choice == "6":
                try:
                    product_id = int(input("Enter Product ID to delete: "))
                    self.service.delete_product(product_id)
                    print("Product deleted successfully.")
                except ValueError as e:
                    print(e)   
            elif choice == "7":
                self.add_multiple_products()                   

            elif choice == "8":
                print("Exiting...")
                break

            else:
                print("---------Invalid choice. Please try again.-----------")


    def add_multiple_products(self):
        products = []
        print("\nEnter multiple products (type 0 as name to finish)")

        while True:
            name = input("Product Name: ")
            if name == "0":
                break

            category = input("Category: ")
            try:
                price = float(input("Price: "))
            except ValueError:
                print("Invalid price. Try again.")
                continue

            products.append(Product(None, name, category, price))

        if not products:
            print("No products added.")
            return

        try:
            self.service.add_multiple_products(products)
            print("Multiple products added successfully!")
        except Exception as e:
            print("Error:", e)
          
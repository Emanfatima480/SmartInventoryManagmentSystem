from services.inventory_services import InventoryService
class InventoryCLI:
    def __init__(self):
        self.service= InventoryService()
    def inventory_menu(self):
        while True:
            print("\n=== Inventory Menu ===")
            print("1. View Stock")
            print("2. View All Stocks")
            print("3. Add Stock")
            print("4. Remove Stock")
            print("0. Back")

            choice = input("Choose option: ")
            try:
                if choice == "1":
                    product_id = int(input("Product ID: "))
                    stock=self.service.get_stock(product_id)
                    if stock:
                        print(f"Quantity: {stock.quantity}")
                    else:
                        print("No stock found")
                elif choice == "2":
                    stocks=self.service.get_all_stocks()
                    if not stocks:
                        print("No stocks available.")
                    else:
                        print("\nProduct ID | Product Name | Quantity")
                        for product_id, name, quantity in stocks:
                            print(f"{product_id:<10} | {name:<12} | {quantity}")
                
                elif choice == "3":
                    product_id = int(input("Product ID: "))
                    units=int(input("Units to add:"))
                    self.service.add_stock(product_id,units)
                    print("Stock added successfully.")
                elif choice == "4":
                    product_id=int(input("Product_id: "))
                    units=int(input("Units to remove:"))
                    self.service.remove_stock(product_id,units)
                    print("Stock removed Successfully.")
                elif choice == "0":
                    break
                else:
                    print("Invalid choice. Please try again.")
            except ValueError as e:
                print(f"Error: {e}")        



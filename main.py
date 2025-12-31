# main.py
from product import Product
from product_manager import ProductManager

# Kreiraj ProductManager
manager = ProductManager()

# Dodaj proizvode
product1 = Product("Laptop", 1000, 10)
product2 = Product("Smartphone", 500, 20)
manager.add_product(product1)
manager.add_product(product2)

# Prikaz proizvoda i ukupne vrednosti inventara
manager.display_products()
print(manager.total_inventory_value())

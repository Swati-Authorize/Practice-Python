class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display_product(self):
       print(f"Product Name: {self.name}")
       print(f"Price: {self.price}")

class Electronics(Product):
    def warranty(self):
        print("Warranty: 1 year")

class Clothing(Product):
    def size_chart(self):
        print("Available sizes: S, M, L, XL")

laptop = Electronics("Laptop", 80000)
laptop.display_product()
laptop.warranty()

print()

shirt = Clothing("T-Shirt", 500)
shirt.display_product()
shirt.size_chart()

              

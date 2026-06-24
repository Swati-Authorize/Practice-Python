class Product:
    def calculate_discount(self, price):
        pass

class Electronics(Product):
    def calculate_discount(self, price):
        return price * 0.10  
    
class Clothing(Product):
    def calculate_discount(self, price):
        return price * 0.20
    
class Grocery(Product):
    def calculate_discount(self, price):
        return price * 0.05
    
products = [Electronics(), Clothing(), Grocery()]

for product in products:
    print("Discount:", product.calculate_discount(1000))
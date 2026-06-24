
class Product:
    def __init__(self, name, stock):
        self.name = name
        self.__stock = stock

    def add_stock(self, quantity):
        if quantity > 0:
            self.__stock += quantity

    def sell_product(self, quantity):
        if 0 < quantity <= self.__stock:
            self.__stock -= quantity
            print(f"Sold {quantity} units of {self.name}")

        else:
            print("Insufficient stock")

    def get_stock(self):
        return self.__stock
    
product = Product("Laptop", 50)

product.sell_product(5)
print("Current Stock:", product.get_stock())
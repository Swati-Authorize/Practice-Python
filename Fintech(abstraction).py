from abc import ABC, abstractmethod

class PaymentMethod(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(PaymentMethod):

    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card.")

class UPI(PaymentMethod):

    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI.")

class Netbanking(PaymentMethod):

    def pay(self, amount):
        print(f"Paid ₹{amount} using Netbanking.")

payments = [CreditCard(), UPI(), Netbanking()]

for p in payments:
    p.pay(5000)
    
    
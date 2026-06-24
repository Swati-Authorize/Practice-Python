class Payment:
    def process_payment(self, amount):
        pass

class CreditCardPayment(Payment):
    def process_payment(self, amount):
        print(f"Processing credit card payment of ${amount}")

class UPI(Payment):
    def process_payment(self, amount):
        print(f"Processing UPI payment of ${amount}")

class wallet(Payment):
    def process_payment(self, amount):
        print(f"Processing wallet payment of ${amount}")

payments = [CreditCardPayment(), UPI(), wallet()]

for payment in payments:
    payment.process_payment(100)
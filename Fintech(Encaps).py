class BankAccount:

    def __init__(self, account_holder):
        self.account_holder = account_holder
        self.__balance = 0

    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount
            print(f"Deposited ₹{amount}")

    def withdraw(self, amount):

        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn ₹{amount}")
        else:
            print("Insufficient Balance")

    def get_balance(self):
        return self.__balance


account = BankAccount("Swathi")

account.deposit(10000)

account.withdraw(3000)

print("Balance:", account.get_balance())
class BankAccount:
    def __init__(self, account_no, balance):
        self.account_no = account_no
        self.balance = balance

    def show_balance(self):
        print(f" Balance: {self.balance}")

class SavingsAccount(BankAccount):
    def add_interest(self):
        self.balance += self.balance * 0.05
        print("Interest added")

class CurrentAccount(BankAccount):
    def overdraft_facility(self):
        print("Overdraft facility available")

savings = SavingsAccount("SA101", 5000)
savings.show_balance()
savings.add_interest()
savings.show_balance()

print()

current = CurrentAccount("CA202", 10000)
current.show_balance()
current.overdraft_facility()
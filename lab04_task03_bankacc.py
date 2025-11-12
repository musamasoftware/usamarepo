class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def show_balance(self):
        print("Final balance:", self.balance)

account = BankAccount("Laiba", 30890)
account.deposit(6700)
account.withdraw(500)
account.show_balance()
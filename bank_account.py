class BankAccount:
    def __init__(self, balance):
        self.balance = balance  

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient funds!")

    def get_balance(self):
        return self.balance



my_account = BankAccount(101)
my_account.deposit(1000)
my_account.withdraw(400)
print("Current Balance:", my_account.get_balance())

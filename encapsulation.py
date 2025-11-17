class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        if self.balance >= amount:
         self.balance += amount

    def withdraw(self,amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print("You don't have enough money")

    def get_balance(self):
        return self.balance

account = BankAccount("John",500)
account.deposit(100)
account.withdraw(7900)
print("Balance: KES",account.get_balance())
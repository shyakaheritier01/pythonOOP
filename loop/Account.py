

class Account:
    def __init__(self, username, balance):
        self.username = username
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance is {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance is {self.balance}")


# Create object (outside class)
account1 = Account("Mugisha", 1000)

# Call methods
account1.deposit(500)
account1.withdraw(200)
                    
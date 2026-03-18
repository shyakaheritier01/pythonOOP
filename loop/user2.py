class User:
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


# Create objects (OUTSIDE the class)
user1 = User("Mugisha", 100)
user2 = User("Shyaka", 50)

# Call methods
user1.deposit(50)
user2.withdraw(20)
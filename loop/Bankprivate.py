class BankAccount:
    def __init__(self, balance):
        self.__balance = balance 

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited successfully: {amount}. New balance: {self.__balance}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient funds")
        else:
            self.__balance -= amount
            print(f"Withdraw successfully: {amount}. New balance: {self.__balance}")

    def get_balance(self):
        return self.__balance 


# 👉 Create object OUTSIDE the class
account = BankAccount(1000)

account.deposit(500)
account.withdraw(200)

print("Final Balance:", account.get_balance())


    
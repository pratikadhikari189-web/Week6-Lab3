# Account Class
class Account:
    def __init__(self, acc_number, balance=0):
        self.acc_number = acc_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance!")

    def display_balance(self):
        print("Current Balance:", self.balance)


# Customer Class
class Customer:
    def __init__(self, name, account):
        self.name = name
        self.account = account


# Transaction Class
class Transaction:
    def __init__(self, amount, t_type):
        self.amount = amount
        self.t_type = t_type


# Testing
acc1 = Account(101, 0)
cust1 = Customer("Aayu", acc1)

cust1.account.deposit(200)
cust1.account.withdraw(100)
cust1.account.display_balance()
''' OOP_Bank Account
banking.py
Chris Coggins Nov 30/2026

This program creates the back end functionality to implement a basic Bank account including transactional processes (deposit, withdrawal, and balance information)
'''
from dataclasses import dataclass
from datetime import datetime

class Transaction(): # represents a single monetary transaction
    def __init__(self, amount,timestamp = None): # Represents a single instance of a single transaction
        self.amount = amount # copy the amount passed to the self instance


        if not isinstance(amount, (int, float)) or isinstance(amount, bool): # Verify the amount Passed is a Numeric
            raise TypeError(f"Expected a numeric value") # Raise a type Error if not Numeric

        if timestamp is None: # check is timestamp was passed in
            self.timestamp = datetime.now().strftime("%Y-%m-%d") # Set the timestamp to datetime.now if no passed in
        else:
            self.timestamp = timestamp  # copy the timestamp passed to the self instance

    def __str__(self): # Create the __str__ representation for the transaction class
        return f"str:,{self.timestamp} {self.amount:.2f}"

    def __repr__(self): # Create the __repr__ representation for the transaction class
        return f"repr:Transaction Date: {self.timestamp!r} Transaction amount:{self.amount!r})"


class Account(): #represents a single account
    def __init__(self):  # Represents a single instance of a single account
        self.transactions = [] # initialize transactions list


    def deposit(self, amount,timestamp = None): #define deposit method, takes the account, an ammount, and the otional timestamps as parameters
        transaction = Transaction(amount,timestamp) # cretae the transaction object
        if amount <= 0: # verify amount must be positive for a deposit to occur
            raise ValueError("Withdrawal amount must be greater than zero.") # raise value error is amount is negative
        self.transactions.append((transaction.amount, transaction.timestamp)) # append the trnsaction object to the teansaction list

    def balance(self): #define the balance method
        return sum(transaction[0] for transaction in self.transactions) #returns the sum of all transactions in the transactions list

    def withdrawl(self, amount,timestamp = None): #define deposit method, takes the account, an ammount, and the otional timestamps as parameters
        if amount <= 0: # verify amount is positive negative to be added later
            raise ValueError("Withdrawal amount must be greater than zero.") # raise value error is amount is negative
        transaction = Transaction(-amount, timestamp)  # create the transaction object NOTE the negative for a withdrawl
        self.transactions.append((transaction.amount, transaction.timestamp)) # append the trnsaction object to the teansaction list

    def list_transactions(self): #creates the method to retrieve the transactions list

        return self.transactions # Returns the transactions list

def main():
    account1 = Account() # create account 11
    account2 = Account() # Create account 2
    account1.deposit(100, ) #preform a deposit
    account1.withdrawl(50, ) #Perform a withdrawl
    balance1 = account1.balance() # get the balance
    print(f'Account 1 balance: {balance1}') #print the balance
    list1 = account1.list_transactions() # get the transactions list
    print(*list1, sep='\n') #print the transactions list

    account2.deposit(100, ) #preform a deposit
    account2.withdrawl(50, ) #Perform a withdrawl
    balance2 = account1.balance() # get the balance
    print(f'Account 2 balance: {balance2}') #print the balance
    list2 = account2.list_transactions() # get the transactions list
    print(*list2, sep='\n') #print the transactions list


if (__name__ == "__main__"):
    main()

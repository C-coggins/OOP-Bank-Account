''' OOP_Bank Account
banking.py
Chris Coggins Nov 30/2026

This program creates the back end functionality to implement a basic Bank account including transactional processes (deposit, withdrawal, and balance information)
'''

from datetime import datetime

class Transaction():
    def __init__(self, amount,timestamp = None):
        self.amount = amount
        self.timestamp = timestamp

        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError(f"Expected a numeric value")

        if timestamp is None:
            self.timestamp = datetime.now().strftime("%Y-%m-%d")
        else:
            self.timestamp = timestamp


    def __str__(self):
        return f"str:,{self.timestamp} {self.amount:.2f}"

    def __repr__(self):
        return f"repr:Transaction Date: {self.timestamp!r} Transaction amount:{self.amount!r})"

def main():
    transaction1 = Transaction(10, )
    print(transaction1)
    print(f'{transaction1 !r}')

if (__name__ == "__main__"):
    main()

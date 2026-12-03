''' OOP_Bank Account
banking.py
Chris Coggins Nov 30/2026

This program creates the back end functionality to implement a basic Bank account including transactional processes (deposit, withdrawal, and balance information)
'''

class Transaction():
    def __init__(self, amount):
        self.amount = amount
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError(f"Expected a numeric value")

    def __str__(self):
        return f"str:,{self.amount:.2f}"

    def __repr__(self):
        return f"repr:Transaction(amount={self.amount!r})"

def main():
    transaction1 = Transaction(10)
    print(transaction1)
    print(f'{transaction1 !r}')

if (__name__ == "__main__"):
    main()

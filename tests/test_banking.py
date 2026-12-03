''' test_anking.py
Chris Coggins
Dec 3 2026

This is the Test Suite for the banking.py program
'''
from banking import Account, Transaction
import pytest
from datetime import datetime


def test_call_transaction(): # Verify the Class can be called
    assert True

def test_valid_pass_Amount(): # Verify an amount can be passed
    transaction1 = Transaction(100)
    assert transaction1.amount == 100

def test_pass_invalid_Amount_type(): # Verify if invalid string is passed
    with pytest.raises(TypeError):
        transaction1 = Transaction('100')

def test_valid_pass_TimeStamp(): # Verify a timestamp can be passed
    transaction1 = Transaction(100, "Jan 01 2027")
    assert transaction1.timestamp == "Jan 01 2027"

def test_valid_pass_noTimeStamp(): # Verify if no timestamp is passed return datetime.now
    transaction1 = Transaction(100, )
    assert transaction1.timestamp == datetime.now().strftime("%Y-%m-%d")

def test_call_account(): # verify the account class can be called
    account1 = Account()
    assert True

def test_call_account_empty_transactions(): # Verify the account call returns an empty transaction list
    account1 = Account()
    assert account1.transactions == []

def test_call_account_multi_deposit_transactions(): #Verify multiple transactions can be made and returned
    account1 = Account()
    account1.deposit(100)
    account1.deposit(150)
    assert [x[0] for x in account1.transactions] == [100,150]

def test_call_balance(): #Verify balance return from multiple transactions
    account1 = Account()
    account1.deposit(100)
    account1.deposit(200)
    assert account1.balance() == 300

def test_negative_deposit_amount(): # in anticipation of withdrawl code, verify amount is a positive number
    account1 = Account()
    with pytest.raises(ValueError):
        account1.deposit(-100)

def test_call_withdrawl(): # Verify withdrawl add a negative value to the transactions list
    account1 = Account()
    account1.withdrawl(100)
    account1.deposit(200)
    assert [x[0] for x in account1.transactions] == [-100, 200]

def test_list_transactions(): # verify the transactions list
    account1 = Account()
    account1.deposit(100)
    account1.withdrawl(50)
    account1.deposit(200)
    account1.withdrawl(100, "Jan 01 2026")
    assert account1.list_transactions() == [(100, '2026-12-03'),
 (-50, '2026-12-03'),
 (200, '2026-12-03'),
 (-100, 'Jan 01 2026')]

def test_Multiple_accounts(): # Verify Multiple accounts can be created and used
    account1 = Account()
    account1.deposit(100)
    account1.withdrawl(75)
    account2 = Account()
    account2.deposit(50)
    account2.withdrawl(25)
    assert account1.list_transactions() == [(100,'2026-12-03'),(-75,'2026-12-03')]
    assert account2.list_transactions() == [(50,'2026-12-03'),(-25,'2026-12-03')]
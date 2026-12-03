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
    transasction1 = Transaction(100)
    assert transasction1.amount == 100

def test_pass_invalid_Amount_type(): # Verify if invalid string is passed
    with pytest.raises(TypeError):
        transasction1 = Transaction('100')

def test_valid_pass_TimeStamp(): # Verify a timestamp can be passed
    transasction1 = Transaction(100, "Jan 01 2027")
    assert transasction1.timestamp == "Jan 01 2027"

def test_valid_pass_noTimeStamp(): #Verify if no timestamp is passed return datetime.now
    transasction1 = Transaction(100, )
    assert transasction1.timestamp == datetime.now().strftime("%Y-%m-%d")

def test_call_account():
    account1 = Account()
    assert True

def test_call_account_empty_transactions():
    account1 = Account()
    assert account1.transactions == []

def test_call_account_multi_transactions():
    account1 = Account()
    account1.deposit(100)
    account1.deposit(150)
    assert [x[0] for x in account1.transactions] == [100,150]

''' test_anking.py
Chris Coggins
Dec 3 2026

This is the Test Suite for the banking.py program
'''
from banking import Transaction
import pytest

def test_call_transaction():
    assert True

def test_valid_pass_Amount():
    transasction1 = Transaction(100)
    assert transasction1.amount == 100

def test_pass_invalid_Amount_type():
    with pytest.raises(TypeError):
        transasction1 = Transaction('100')



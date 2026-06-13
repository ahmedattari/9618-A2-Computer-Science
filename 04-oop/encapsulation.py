"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 20 Object-Oriented Programming
Topic: Encapsulation (private attributes, getters and setters)

Description:
    Encapsulation hides an object's internal data and exposes it only
    through controlled methods. A leading double underscore (__) marks
    an attribute as private. Access is given through a 'getter'
    (accessor) and changes go through a 'setter' (mutator), which can
    validate the new value before storing it.

Expected output:
    Balance: 500
    Balance: 700
    Deposit must be positive — rejected
    Balance: 700
"""


class BankAccount:
    def __init__(self, opening_balance):
        self.__balance = opening_balance      # private attribute

    def get_balance(self):                    # getter / accessor
        return self.__balance

    def deposit(self, amount):                # setter / mutator
        if amount <= 0:
            print("Deposit must be positive — rejected")
            return
        self.__balance += amount


if __name__ == "__main__":
    account = BankAccount(500)
    print(f"Balance: {account.get_balance()}")

    account.deposit(200)
    print(f"Balance: {account.get_balance()}")

    account.deposit(-50)                       # invalid — blocked
    print(f"Balance: {account.get_balance()}")

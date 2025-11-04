# module/book_bank.py

class BookBank:
    def __init__(self, account, bank, amount=0):
        self.account = account
        self.bank = bank
        self.amount = float(amount)
        self.books = []

    def withdraw_amount(self, amount):
        amount = float(amount)
        if amount <= 0:
            return False, "balance must be greater than 0"
        if amount > self.amount:
            return False, "insufficient funds"
        self.amount -= amount
        return True, f"withdrew {amount} baht from account {self.account} (remaining {self.amount} baht)"

    def deposit_amount(self, amount):
        amount = float(amount)
        if amount <= 0:
            return False, "balance must be greater than 0"
        self.amount += amount
        return True, f"deposited {amount} baht into account {self.account} (new balance {self.amount} baht)"

    def __repr__(self):
        return f"<BookBank account={self.account} balance={self.amount}>"

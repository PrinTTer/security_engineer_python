# module/foundation.py
from module.book_bank import BookBank

class Foundation:
    def __init__(self, name):
        self.name = name
        self.accounts = []   
        self.cases = []

    def add_account(self, account):
        self.accounts.append(account)
        print(f"success add account {account.account} in {self.name}")

    def has_account(self):
        return len(self.accounts) > 0

    def add_case(self, title, status="open", target=None):
        if not self.has_account():
            return False, "fundation has no account, can't add case"
        case = Case(title, status, self, target)
        self.cases.append(case)
        return True, case

    def list_accounts(self):
        if not self.accounts:
            print("list of accounts is empty")
            return
        print("list of accounts:")
        for a in self.accounts:
            print(f"- {a.account} ({a.bank}) balance {a.amount} baht")

    def list_cases(self):
        if not self.cases:
            print("list of cases is empty")
            return
        print("list of cases:")
        for c in self.cases:
            print(f"- {c.title} | funds received: {c.funds} | status: {c.status} | target: {c.target}")

    def __repr__(self):
        return f"<Foundation {self.name} accounts={len(self.accounts)} cases={len(self.cases)}>"

class Case:
    def __init__(self, title, status, foundation, target=None):
        self.title = title
        self.foundation = foundation
        self.funds = 0.0
        self.status = status
        self.target = float(target) if target else None

    def add_funds(self, amount):
        amount = float(amount)
        if amount <= 0:
            return False, "amount must be greater than 0"
        self.funds += amount

        if self.target is not None and self.funds >= self.target:
            self.status = "closed"

        return True, f"added {amount} baht to case {self.title} (total {self.funds} baht)"

    def __repr__(self):
        return f"<Case {self.title} funds={self.funds} status={self.status}>"

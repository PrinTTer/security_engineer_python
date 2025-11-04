# module/donation.py
from module.book_bank import BookBank
from module.foundation import Foundation, Case

class Donation:
    def __init__(self, amount, donor_name, case):
        self.amount = float(amount)
        self.donor_name = donor_name
        self.case = case

    def make_donation(self, donor_account):
        foundation = self.case.foundation

        if not foundation.has_account():
            return False, f"{foundation.name} has no account to receive donation"

        receiving_account = foundation.accounts[0]

        success, msg = donor_account.withdraw_amount(self.amount)
        if not success:
            return False, msg

        success2, msg2 = receiving_account.deposit_amount(self.amount)
        if not success2:
            donor_account.deposit_amount(self.amount)
            return False, msg2 + " (canceled donation)"

        ok, msg3 = self.case.add_funds(self.amount)

        return True, f"{msg}\n{msg2}\n{msg3}\nThank you {self.donor_name} for your donation!"

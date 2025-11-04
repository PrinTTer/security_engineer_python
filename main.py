# main.py
from module.book_bank import BookBank
from module.foundation import Foundation
from module.donate import Donation

foundation = Foundation("Helping Hands")
print(foundation)

foundation_account = BookBank("HelpingHandsMain", "Bangkok Bank", 100.0)
foundation.add_account(foundation_account)

ok, result = foundation.add_case("Flood Relief 2025", status="open", target=500)
if ok:
    flood_case = result
    print("Created case:", flood_case)
else:
    print("Failed to create case:", result)

donor1 = BookBank("AliceAcc", "SCB", 300)
donor2 = BookBank("BobAcc", "KBank", 100)

donation1 = Donation(200, "Alice", flood_case)
success, message = donation1.make_donation(donor1)
print("\n-- Alice Donation --")
print(message)

donation2 = Donation(200, "Bob", flood_case)
success, message = donation2.make_donation(donor2)
print("\n-- Bob Donation --")
print(message)

donation3 = Donation(300, "Alice", flood_case)
success, message = donation3.make_donation(donor1)
print("\n-- Alice Donation 2 --")
print(message)

print("\n=== summary 1 ===")
foundation.list_accounts()
foundation.list_cases()

donor1.deposit_amount(300)
donation4 = Donation(400, "Alice", flood_case)
success, message = donation4.make_donation(donor1)
print("\n-- Alice Donation 3 --")
print(message)

print("\n=== summary 2 ===")
foundation.list_accounts()
foundation.list_cases()

import bank
import os

if not os.path.exists("bank.db"): 
    bank.init_local_db()


bank.create_user("john")
bank.create_user("pete")
bank.transfer("john", "pete", 10.0**100, "mony")
print(f"John's balance: {bank.balance('john')}")
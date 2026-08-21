import bank
import os

if os.path.exists("bank.db"): os.remove("bank.db")

bank.init_local_db()
bank.create_user("john")
bank.create_user("pete")
bank.transfer("john", "pete", 10.0**100, "mony")
print(bank.balance("john"))
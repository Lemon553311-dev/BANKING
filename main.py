import bank
import os

if not os.path.exists("bank.db"): 
    bank.init_local_db()
    bank.create_user("john")
    bank.create_user("pete")

print(bank.transfer("john", "pete", 0, "mony"))
print(f"john balance: {bank.balance('john')}")
print(f"pete balance: {bank.balance('pete')}")

for i in range(5000):
    bank.transfer("john", "pete", 0, f"troll'd. lol. lmao even ({i})")
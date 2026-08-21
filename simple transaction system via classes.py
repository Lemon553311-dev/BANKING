class Bank():
    bal=0
    taxbalance=0
    def addbalance(self, money):
        self.bal+=money
    def removebalance(self, money):
        # i dont care about this enough
        tax=money*0.1
        Bank.taxbalance+=tax
        self.bal-=money-tax
    def checkbalance(self):
        return self.bal
    
def pay(sender, receiver, amount):
    if amount > sender.checkbalance():
        print('no money')
    else:
        sender.removebalance(amount)
        receiver.addbalance(amount)


john = Bank()
bob = Bank()

john.addbalance(10000000000)
print(f"john: {john.checkbalance()}")

print(f"bob: {bob.checkbalance()}")
pay(john, bob, 100)
# maybe later if i feel like fixing it
print(f"Bob's balance after payment: {bob.checkbalance()}")
print(f"John's balance after payment: {john.checkbalance()}")
print(f"Bank tax balance: {Bank.taxbalance}")
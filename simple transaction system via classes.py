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
print(john.checkbalance())

print(bob.checkbalance())
pay(john, bob, 100)
print(bob.checkbalance())
print(john.checkbalance())
print(Bank.taxbalance)
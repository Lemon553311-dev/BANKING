taxbalance=float(0)
taxrate=0.1 # 0 to 1
class Bank():
    bal=float(0)
    def addbalance(self, money):
        self.bal+=money
    def removebalance(self, money):
        # i dont care about this enough
        global taxbalance
        tax=money*taxrate
        taxbalance+=tax
        self.bal-=money+tax
    def checkbalance(self):
        return self.bal
    
def pay(sender, receiver, amount):
    reqbal = sender.checkbalance()+amount*taxrate

    if reqbal > sender.checkbalance():
        print('BROKE ASS')
    else:
        sender.removebalance(amount)
        receiver.addbalance(amount)


john = Bank()
bob = Bank()

john.addbalance(100)
print(f"john balance 1: {john.checkbalance()}")

print(f"bob balance 1: {bob.checkbalance()}")
pay(john, bob, 100)
print(f"bob balance 2: {bob.checkbalance()}")
print(f"john balance 2: {john.checkbalance()}")
print(f"Tax collection: {taxbalance}")
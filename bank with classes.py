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
    tax=amount*taxrate
    reqbal = amount+tax

    print(f"tax: {tax}")
    print(reqbal, sender.checkbalance())

    if reqbal > sender.checkbalance():
        print('BROKE ASS')
    else:
        sender.removebalance(amount)
        receiver.addbalance(amount)


john = Bank()
bob = Bank()

john.addbalance(110)

print(f"john balance 1: {john.checkbalance()}")
print(f"bob balance 1: {bob.checkbalance()}\n")

pay(john, bob, 100)

print(f"\nbob balance 2: {bob.checkbalance()}")
print(f"john balance 2: {john.checkbalance()}")
print(f"Tax collection: {taxbalance}")
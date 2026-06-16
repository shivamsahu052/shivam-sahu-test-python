# Q3. Create Abstract class Payment with: (3 Marks)
# • Abstract method pay()
# • Abstract method receipt()
# Create 2 child classes: GPay and CreditCard — implement both methods.
# Create objects and call all methods.
# Section 2 — Exception Handling (10 Marks)

from abc import ABC, abstractclassmethod


class Payment(ABC):
    @abstractclassmethod
    def pay(self):
        pass
    @abstractclassmethod
    def reciept(self):
        pass
def __init__(pay,self):
    print("pay money")

def payreciept(self):
    print("payment reciept")


class Gpay(Payment):
    def pay(self):
        print("pay")

    def reciept(self):
        print("print reciept")

class creditcard(Payment):
    def pay(self):
        print("pay by creditcard")

    def reciept(self):
        print("print reciept")

gpay = Gpay()
gpay.pay()
gpay.reciept()


card = creditcard()
card.pay
card.reciept()
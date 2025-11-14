class BankAccount():
    def __init__(self,an,b):
        self.an=an
        self.b=b

    def withdraw(self,amt):
        if amt<self.b:
            self.b=self.b-amt
            return True
        
    def deposit(self, amt):
        self.b=self.b+amt
        
    def transfer_funds(fro,to,amt):
        if fro.withdraw(amt):
            to.deposit(amt)
            return fro, to
    def display(self):
        print("Account (",self.an,") Balance is:",self.b)
        
a1=BankAccount(1234,50000)
a2=BankAccount(4321,50000)
a1.display()
a2.display()
a1,a2=BankAccount.transfer_funds(a1,a2,3000)
a1.display()
a2.display()

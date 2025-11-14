class Bank:
    def __init__(self,id,bal):
        self.id=id
        self.bal=bal
    def deposit(self,amt):
        if amt>0:
            self.bal+=amt
            return True
        return False
    def withdraw(self,amt):
        if(self.bal>amt):
            self.bal-=amt
            return True
        return False
    def transfer(fro, to, amt):
        if fro.withdraw(amt):
            to.deposit(amt)
            return fro,to
        else:
            print("Failed Transaction")
            return to,fro
    def display(self):
        print("Balance: ",self.bal)
c1=Bank(101,15000)
c2=Bank(102,16000)

print("Initial Balance")
c1.display()
c2.display()
print("After Transfer")
c1,c2=Bank.transfer(c1,c2,5000)
c1.display()
c2.display()

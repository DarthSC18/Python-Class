class Complex:
    def __init__(self,r,c):
        self.r=r
        self.c=c
    def add(self,rnu,inu):
        self.r=self.r+rnu
        self.c=self.c+inu
    def display(self):
        print("Sum=",self.r,"+",self.c,"i")
    def add2ob(self,other):
        r=self.r+other.r
        c=self.c+other.c
        return Complex(r,c)
    
n1=Complex(8,2)
n2=Complex(8,2)
n3=n1.add2ob(n2)
n1.display()
n2.display()
n3.display()

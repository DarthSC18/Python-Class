class Book:
    def __init__(self,title,author,price,sq):
        self.title=title
        self.author=author
        self.price=price
        self.sq=sq
    def sell_book(self,qty):
        if self.sq>qty:
            self.sq-=qty
            return True
        else:
            print("Out of Stock")
            return False
    def add_stock(self,qty):
        self.sq+=qty
        return self.sq
    def display(self):
        print(f"Title: {self.title}, Author: {self.author}, Price: {self.price}, Stock: {self.sq}")

b1=Book("War and Peace", "Leo Tolstot", 500, 10)
b2=Book("Crime and Punishment", "Fyodor Doestovsky", 400, 15)
b1.display()
b2.display()
b1.sell_book(2)
b2.sell_book(20)
b2.add_stock(5)
b1.display()
b2.display()

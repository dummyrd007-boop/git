class Library:
    def __init__(self,sname,bname):
        self.sname=sname
        self.bname=bname
        self.noofoverdue=0
        self.total=0

    def fine(self):
        self.noofoverdue=int(input("Enter the number of overdue days: "))
        if self.noofoverdue<0:
            print("Invalid input.enter a valid one")
            return False
        
        if self.noofoverdue>10:
            self.total=10*self.noofoverdue
        elif self.noofoverdue>=6 and self.noofoverdue<=10:
            self.total=5*2+(self.noofoverdue-5)*5
        else:
            self.total=2*self.noofoverdue
        return True

    def display(self):
        print("Student name: ",self.sname)
        print("Book name: ",self.bname)
        print("Number of overdue days: ",self.noofoverdue)
        if self.noofoverdue==0:
            print("Fine amount=0.0")
        else:
            print("Fine amount: ",self.total)

        print("Thankyou....")
        return True
name=input("enter your name: ")
obj=Library(name,"Wings of Fire")
if obj.fine():
    obj.display()

'''

enter your name: Ram
Enter the number of overdue days: 7
Student name:  Ram
Book name:  Wings of Fire
Number of overdue days:  7
Fine amount:  20
Thankyou....

'''

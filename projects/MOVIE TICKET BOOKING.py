class Movieticketbooking:
    def __init__(self,name):
        self.name=name
        self.total=0
        self.movie=""
        self.nooftickets=0
        self.price=0
        self.finalbill=0

    def selectmovie(self):
        print("movieslist\n")
        print("1.Pushpa")
        print("2.RRR")
        print("3.Kalki")
        choice=int(input("select your movie: "))
        if choice==1:
            self.movie="Pushpa"
        elif choice==2:
            self.movie="RRR"
        elif choice==3:
            self.movie="Kalki"
        else:
            print("inavlid input....")
            return False
        return True

    def booktickets(self):
        print("\n select seat type")
        print("1.Normal- 150rs")
        print("2.Premium- 250rs")
        print("3.VIP - 350rs")
        self.nooftickets=int(input("enter no of tickets: "))
        seattype=int(input("enter the seat type: "))
        if seattype==1:
            self.price=150
        elif seattype==2:
            self.price=250
        elif seattype==3:
            self.price=350
        else:
            print("invalid seat selection")
            return False
        self.finalbill=self.nooftickets*self.price
        return True
        
    def Finalbill(self):
        print("Customer name: ",self.name)
        print("Movie name: ",self.movie)
        print("Price per ticket: ",self.price)
        print("No of tickets: ",self.nooftickets)
        print("Total amount: ",self.finalbill)
        print("Enjoy your movie....!")
        
name=input("enter your name:  ")
obj=Movieticketbooking(name)
if obj.selectmovie():
    if obj.booktickets():
        obj.Finalbill()

'''
enter your name:  Tara
movieslist

1.Pushpa
2.RRR
3.Kalki
select your movie: 2

 select seat type
1.Normal- 150rs
2.Premium- 250rs
3.VIP - 350rs
enter no of tickets: 3
enter the seat type: 2
Customer name:  Tara
Movie name:  RRR
Price per ticket:  250
No of tickets:  3
Total amount:  750
Enjoy your movie....!
'''

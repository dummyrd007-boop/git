class Bankacc:
    def __init__(self,balance,password):
        self.__balance=balance
        self.__password=password
    def deposit(self,amount):
        if amount<=0:
            print("invalid amount,try again")
        else:
            self.__balance+=amount
            print(f"{amount} deposited successfully")
    def withdraw(self,am):
        if am>self.__balance:
            print("insufficient balance")
        else:
            self.__balance-=am
            print(f"{am} withdrawn successfully")

    def getBalance(self):
        return f"The account balance is {self.__balance}"

anu=Bankacc(10000,1234)
anu.deposit(2000)
anu.withdraw(500)
print(anu.getBalance())

'''
2000 deposited successfully
500 withdrawn successfully
The account balance is 11500
'''

balance=10000
try:
    amount=int(input("enter amount: "))
    if amount<=0:
        print("INVALID INPUT!")
    elif amount>balance:
        print("insufficient balance")
    else:
        balance-=amount
        print(f"{amount} withdrawn successfully")
except Exception as e:
    print(e)
finally:
    print("Thankyou")


balance=10000
try:
    amount=int(input("enter amount: "))
    if amount<=0:
        raise Exception("INVALID INPUT!")
    elif amount>balance:
        raise Exception("insufficient balance")
    else:
        balance-=amount
        print(f"{amount} withdrawn successfully")
except Exception as e:
    print(f"The error is {e}")
finally:
    print("Thankyou")

'''
enter amount: -456
The error is INVALID INPUT!
Thankyou
'''

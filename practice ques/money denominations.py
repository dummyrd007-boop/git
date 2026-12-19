amount=int(input())
if amount<0 or amount%100!=0:
    print("Invalid amount")
nf,nt,nh=0,0,0
while amount>0:
    if amount>=500:
        nf=amount//500
        amount=amount%500
    elif amount>=200:
        nt=amount//200
        amount=amount%200
    elif amount>=100:
        nh=amount//100
        amount=amount%100
print(f"500:{nf}")
print(f"200:{nt}")
print(f"100:{nh}")

    

'''
2800
500:5
200:1
100:1
'''

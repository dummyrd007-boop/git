
amount=int(input())
nf,nt,nh=0,0,0
if amount<=0 :
    print("Invalid amount")

else:
    
        
    nf=amount//500
    amount=amount%500

    nt=amount//200
    amount=amount%200

    nh=amount//100
    amount=amount%100
    print(f"500:{nf}")
    print(f"200:{nt}")
    print(f"100:{nh}")

    print(f"total:{nf+nt+nh}")
    

    

'''
2800
500:5
200:1
100:1
total:7
'''

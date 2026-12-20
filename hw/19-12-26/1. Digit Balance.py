n = 58324
es=0
os=0
diff=0
while n>0:
    r=n%10
    if r%2==0:
        es+=r
    else:
        os+=r
    n=n//10
diff=abs(es-os)
print(diff)

'''
6
'''

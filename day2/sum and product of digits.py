n=int(input("enter a num"))
sum=0
p=1
while n>0:
  r=n%10
  sum=sum+r
  p=p*r
  n=n//10
print(sum)
print(p)

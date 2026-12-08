n=int(input("enter: "))
m=n
length=len(str(n))
sum=0

while n>0:
  r=n%10
  sum+=r**length
  n=n//10
  length=length-1
if(m==sum):
  print("Disarium number")
else:
  print("noooo")
  

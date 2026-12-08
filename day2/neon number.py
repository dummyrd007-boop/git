n=int(input("enter:  "))
sq=n**2
sum=0
while sq>0:
  r=sq%10
  sum+=r
  sq=sq//10
if(sum==n):
  print("Neon number")
else:
  print("not ")

t=9
n=int(input("enter: "))
sum=0
next=0
if(n<=0):
  print("invalid")
for i in range(0,n):
  next=next*10
  next+=t
  print(next)
  sum+=next
print(f"Sum is {sum}")

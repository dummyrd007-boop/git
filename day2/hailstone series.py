n=int(input("enter:  "))

print(n,end=" ")
while n!=1:
  if n%2!=0:
    n=3*n+1
    print(int(n),end=" ")
  else:
    n=n/2
    print(int(n),end=" ")


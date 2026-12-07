a,b,c=map(int,input("enter 3 numbers ").split())
if a>b and a>c:
  print(f"{a} is largest")
elif b>c:
  print(b)
else :
  print(c)

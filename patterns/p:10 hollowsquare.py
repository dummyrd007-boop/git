n=int(input("enter: "))
for i in range(n):
  for j in range(n):
    if i==0 or i==n-1:
      print("*",end=" ")
    else:
      if j==0 or j==n-1:
        print("*",end=" ")
      else:
        print("-",end=" ")
  print()

# 2nd approach
n=int(input("enter: "))
for i in range(n):
  for j in range(n):
    if i==0 or i==n-1 or j==0 or j==n-1: 
      print("*",end=" ")
    else:
      print("-",end=" ")
  print()
  

'''
enter: 4
* * * * 
* - - * 
* - - * 
* * * * 
'''

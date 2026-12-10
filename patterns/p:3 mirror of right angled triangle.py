n=int(input("enter :"))
for i in range(1,n+1):
  for j in range(n,i,-1):
    print("-",end=" ")
  for k in range(i):
      print("*",end=" ")
      
  print()

# 2nd method
n=int(input("enter :"))
for i in range(1,n+1):
  for j in range(n-i):
    print("-",end=" ")
  for k in range(i):
      print("*",end=" ")
      
  print()


'''
enter :4
---*
--**
-***
****
'''

# note: i denoted space using - for better understanding

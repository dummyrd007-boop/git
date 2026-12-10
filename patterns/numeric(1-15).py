n=int(input("enter :"))
m=1
for i in range(1,n+1):
  for j in range(i):
     print(m,end=" ")
     m=m+1
      
  print()

'''
enter :5
1 
2 3 
4 5 6 
7 8 9 10 
11 12 13 14 15 
'''

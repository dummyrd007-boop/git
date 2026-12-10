n=int(input("enter :"))
c=65
for i in range(1,n+1):
  for j in range(i):
    ans=c
    c+=1
    print(chr(ans),end=" ")
      
  print()

'''
enter :4
A 
B C 
D E F 
G H I J 
'''

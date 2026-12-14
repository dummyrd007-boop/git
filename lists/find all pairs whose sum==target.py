# TWO SUM PROGRAM


l=[0,2,8,55,9,-1,3,-1,11]
target=11
for i in range(len(l)):
  ch=l[i]
  for j in range(i+1,len(l)):
    m=l[j]
    if(ch+m==target):
      print([ch,m])
      
# [0, 11]
# [2, 9]
# [8, 3]


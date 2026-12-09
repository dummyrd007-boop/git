# 1st method
s="python"

f=s[0]
l=s[len(s)-1]
res=""
for i in range (0,len(s)):
  if i==0 :
    temp=f
    f=l
    l=temp
    res+=f
  elif i==len(s)-1:
  
    res+=s[0]
  else:
    res+=s[i]
print(res)

# 2nd method
s="python"
res=s[-1]+s[1:-1]+s[0]
print(res)
  

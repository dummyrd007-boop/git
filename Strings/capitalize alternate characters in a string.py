s1="education"
res=""
for i in range(len(s1)):
  ch=s1[i]
  if i%2==0:
    res+=ch.upper()
    
  else:
    res+=ch.lower()
print(res)

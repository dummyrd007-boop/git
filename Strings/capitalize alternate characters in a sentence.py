s="python is a snake"
res=""
i=0
for ch in s:
  
  
  if ch==" ":
    res+=" "
  else:
    if i%2==0:
      res+=ch.upper()
      
    else:
      res+=ch.lower()
    i+=1
print(res)


# PyThOn Is A sNaKe

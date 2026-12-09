# 1st approach
s="education"
vowels="aeiouAEIOU"
res=""
b=0
for ch in s:
  if ch in vowels and b==0:
    res+=ch
    b=1
       
  elif ch not in vowels:
    res+=ch
  else:
    b=0
print(res)

# 2nd approach
s="education"
vowels="aeiouAEIOU"
res=""
vc=0
for ch in s:
  if ch in vowels:
      vc+=1
      if(vc%2!=0):
        res+=ch
      else:
        continue
  else:
    res+=ch
print(res)

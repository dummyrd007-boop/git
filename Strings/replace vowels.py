# using built-in functions
s="education"
vowels="aeiouAEIOU"
for i in range (len(s)):
  ch=s[i]
  if ch in vowels:
    s=s.replace(ch,'*')
print(s)
  
# without built-in functions
s="education"
vowels="aeiouAEIOU"
res=""
for i in range (len(s)):
  ch=s[i]
  if ch in vowels:
    res+='*'
  else:
    res+=ch
print(res)
  

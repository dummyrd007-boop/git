s="python is a interesting language"
words=s.split(' ')
res=""
n=len(s)
for word in words:
  for ch in word:
    new=word[::-1]
  res+=new
  res+=" "
print(res)
    
# s="hello"
# print(s[::-1])

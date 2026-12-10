s="python is a interesting language"
words=s.split(' ')
max=0
longw=words[0]
for word in words:
  length=len(word)
  if length>max:
    max=length
    longw=word
print(longw)

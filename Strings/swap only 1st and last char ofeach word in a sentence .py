s="python is a interesting language"
words=s.split(' ')
res=""
n=len(s)
for word in words:
  if(len(word)==1):
    res+=word
  else:
 
       new=word[-1]+word[1:len(word)-1]+word[0]+" "
       res+=new
  
print(res)

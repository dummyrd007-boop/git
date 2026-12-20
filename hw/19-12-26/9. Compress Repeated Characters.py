s = "aaabbcaaaa"

res=""
count=1
for i in range(len(s)):
    
    if i + 1 < len(s) and s[i]==s[i+1]:
        count+=1
    else:
        res+=s[i]
        res+=str(count)
        count=1
print(res)

'''
a3b2c1a4
'''

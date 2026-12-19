s="education"
vowel="aeiouAEIOU"
seperatev=""
res=""
for ch in s:
    if ch in vowel:
        seperatev+=ch
count=len(seperatev)-1
for ch in s:
    if ch in vowel :
        res=res+seperatev[count]
        count-=1
    else:
        res+=ch
print(res)


#                OR

s="education"
vowel="aeiouAEIOU"
seperatev=[]
res=""
for ch in s:
    if ch in vowel:
        seperatev+=ch
reversevow=seperatev[::-1]
count=0
for ch in s:
    if ch in vowel :
        res=res+reversevow[count]
        count+=1
    else:
        res+=ch
print(res)


'''
odicatuen
'''

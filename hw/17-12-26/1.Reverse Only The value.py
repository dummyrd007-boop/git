s="education"
v="aeiouAEIOU"
def reverse_vowels(s):
    l=list(s)
    for i in range(0,len(l)):
        for j in range(len(l)-1,i,-1):
            if l[i] in v and l[j] in v:
                temp=l[i]
                l[i]=l[j]
                l[j]=temp
                j-=1
                break
    return "".join(l)
print(reverse_vowels(s))

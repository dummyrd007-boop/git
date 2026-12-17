s="silent"
t="listen"

def is_anagram(s,t):
    c=0
    if(len(s)!=len(t)):
        return False
    for ch in s:
    
        if ch in t:
            c+=1
        
    if c==len(s):
        return True
    return False
 
print(is_anagram(s,t))

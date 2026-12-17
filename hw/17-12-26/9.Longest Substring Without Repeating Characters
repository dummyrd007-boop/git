s = "abcabcbb"
def length_of_longest_substring(s):
  c=0
  maxi=0
  m=[]
  for i in range(len(s)):
    if s[i] not in m:
      m.append(s[i])
      maxi=max(maxi,len(m))
    else:
            while s[i] in m:
                m.pop(0)       
            m.append(s[i])     
    
    
      
  return maxi
print(length_of_longest_substring(s))
    
            

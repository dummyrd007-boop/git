l=[1,2,2,3,1]
freq={i:l.count(i) for i in l}
print(freq)
#              or
m={}
for i in l:
  m[i]=l.count(i)
print(m)

#           or

l=[1,2,2,3,1]
freq={}
for ch in l:
  if ch in freq:
    freq[ch]+=1
  else:
    freq[ch]=1

print (freq)


#           or
l=[1,2,2,3,1]
freq={}
for ch in l:
 freq[ch]=freq.get(ch,0)+1
print (freq)

'''
{1: 2, 2: 2, 3: 1}
'''

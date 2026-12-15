d1={'a':10,'b':20,'c':30}
d2={'b':40,'c':50,'d':60}
for ch in d1:
  for m in d2:
    if ch==m:
      print(ch)

# or 
d1={'a':10,'b':20,'c':30}
d2={'b':40,'c':50,'d':60}
for ch in d1:
  if ch in d2:
    print(ch)

'''
b
c
'''

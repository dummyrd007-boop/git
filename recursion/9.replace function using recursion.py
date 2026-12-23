s="axxb"

def replace(s,x,y):
     res=""
     if len(s)==0:
          return res
     if s[0]==x:
          res+=y
     else:
          res+=s[0]
     return res+replace(s[1:],x,y)

print(replace(s,"x","y"))

'''
ayyb
'''

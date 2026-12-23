s="madam"
def palindrome(s):
    if len(s)<=1:
        return True
    if s[0]!=s[-1]:
        return False
    return palindrome(s[1:-1])

print(palindrome(s))


'''
True
'''

#               OR 



s="racecar"
def rev(s):
     if len(s)==0:
          return s
     return rev(s[1:])+s[0]

# print(rev(s))
revstr=rev(s)
if s==revstr:
     print("Palindrome")
else:
     print("NOPEEEE")
